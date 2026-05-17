package com.lucinova.emissions;

import com.fasterxml.jackson.core.type.TypeReference;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.SerializationFeature;

import java.io.File;
import java.io.IOException;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.Map;

public final class EmissionsCalculator {

    private static final ObjectMapper MAPPER = new ObjectMapper().enable(SerializationFeature.INDENT_OUTPUT);

    public static void main(String[] args) {
        Arguments arguments = Arguments.parse(args);
        Map<String, Object> data = loadJson(arguments.inputPath, new TypeReference<Map<String, Object>>() {});
        Map<String, Double> factors = loadJson(arguments.factorsPath, new TypeReference<Map<String, Double>>() {});

        Map<String, Object> results = new LinkedHashMap<>();
        double grandTotal = 0.0;

        for (String scope : new String[]{"scope1", "scope2", "scope3"}) {
            Map<String, Object> scopeData = toMap(data.get(scope));
            Map<String, Object> scopeResult = computeScope(scopeData, factors);
            results.put(scope, scopeResult);
            grandTotal += toDouble(scopeResult.getOrDefault("total_kgCO2e", 0.0));
        }

        results.put("grand_total_kgCO2e", grandTotal);
        writeJson(arguments.outputPath, results);
        System.out.printf("Wrote results to %s (grand total %.2f kgCO2e)%n", arguments.outputPath, grandTotal);
    }

    private static <T> T loadJson(String path, TypeReference<T> typeReference) {
        try {
            return MAPPER.readValue(new File(path), typeReference);
        } catch (IOException e) {
            throw new RuntimeException("Failed to read JSON file: " + path, e);
        }
    }

    private static void writeJson(String path, Object value) {
        try {
            MAPPER.writeValue(new File(path), value);
        } catch (IOException e) {
            throw new RuntimeException("Failed to write JSON file: " + path, e);
        }
    }

    private static Map<String, Object> computeScope(Map<String, Object> scopeData, Map<String, Double> factors) {
        Map<String, Object> result = new LinkedHashMap<>();
        Map<String, Object> breakdown = new LinkedHashMap<>();
        double total = 0.0;

        for (Map.Entry<String, Object> entry : scopeData.entrySet()) {
            String key = entry.getKey();
            double quantity = toDouble(entry.getValue());
            Double factor = factors.get(key);
            if (factor == null) {
                System.err.printf("Warning: no factor for \"%s\", skipping%n", key);
                continue;
            }

            double emissions = quantity * factor;
            Map<String, Object> item = new LinkedHashMap<>();
            item.put("quantity", quantity);
            item.put("factor", factor);
            item.put("emissions_kgCO2e", emissions);
            breakdown.put(key, item);
            total += emissions;
        }

        result.put("total_kgCO2e", total);
        result.put("breakdown", breakdown);
        return result;
    }

    @SuppressWarnings("unchecked")
    private static Map<String, Object> toMap(Object value) {
        if (value instanceof Map) {
            return (Map<String, Object>) value;
        }
        return Collections.emptyMap();
    }

    private static double toDouble(Object value) {
        if (value instanceof Number) {
            return ((Number) value).doubleValue();
        }
        if (value instanceof String) {
            return Double.parseDouble((String) value);
        }
        throw new IllegalArgumentException("Expected numeric value but got: " + value);
    }

    private static final class Arguments {
        final String inputPath;
        final String factorsPath;
        final String outputPath;

        private Arguments(String inputPath, String factorsPath, String outputPath) {
            this.inputPath = inputPath;
            this.factorsPath = factorsPath;
            this.outputPath = outputPath;
        }

        static Arguments parse(String[] args) {
            String inputPath = null;
            String factorsPath = null;
            String outputPath = "emissions_result.json";

            for (int i = 0; i < args.length; i++) {
                switch (args[i]) {
                    case "--input":
                    case "-i":
                        inputPath = nextArg(args, ++i, "input");
                        break;
                    case "--factors":
                    case "-f":
                        factorsPath = nextArg(args, ++i, "factors");
                        break;
                    case "--output":
                    case "-o":
                        outputPath = nextArg(args, ++i, "output");
                        break;
                    default:
                        throw new IllegalArgumentException("Unknown argument: " + args[i]);
                }
            }

            if (inputPath == null || factorsPath == null) {
                throw new IllegalArgumentException("Required arguments: --input/-i and --factors/-f");
            }
            return new Arguments(inputPath, factorsPath, outputPath);
        }

        private static String nextArg(String[] args, int index, String name) {
            if (index >= args.length) {
                throw new IllegalArgumentException("Missing value for " + name);
            }
            return args[index];
        }
    }
}
