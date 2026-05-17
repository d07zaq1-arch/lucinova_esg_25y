# 배출량 계산기 사용법

설명: 워크스페이스에 있는 PDF에서 텍스트를 추출하고, Scope 1/2/3 배출량을 계산하는 간단한 스크립트 모음입니다.

설치:

```powershell
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

주의: `python` 명령이 `Python`만 출력하거나 실행되지 않으면, 실제 Python 환경이 설치되지 않은 것입니다. 아래 중 하나를 설치하세요.
- Python 공식 웹사이트 https://www.python.org/downloads/
- Microsoft Store에서 Python 설치

설치 후 `where python` 또는 `python --version`을 실행하여 정상 동작을 확인하세요.

PDF 텍스트 추출 예시 (PyMuPDF 사용):

```powershell
python tools\extract_pdfs.py "c:\Users\dwj\Documents\GitHub\lucinova_esg_25y" -o extracted_text
```

PDF가 한글로 깨져 나오면 이미지 렌더링으로 확인하세요:

```powershell
python tools\render_pdfs.py "c:\Users\dwj\Documents\GitHub\lucinova_esg_25y" -o rendered_pages
```

추출된 텍스트를 요약하려면:

```powershell
python tools\summarize_extracted_text.py -i extracted_text -o extracted_summary.json -m extracted_summary.md
```

Windows 실행 배치 파일:

```powershell
run_extract.bat
run_render.bat
run_summary.bat
run_calc.bat
run_pipeline.bat
```

자동 파이프라인 실행:

```powershell
python tools\auto_pipeline.py -d "c:\Users\dwj\Documents\GitHub\lucinova_esg_25y" -o pipeline_output -f factors.json --input-json sample_input_auto.json --results results_auto.json
```

배출량 계산 예시:

```bash
python emissions_calculator.py -i sample_input.json -f factors.json -o results.json
```

Java 버전 빌드 및 실행 예시:

```powershell
cd java
mvn package
java -jar target/emissions-calculator-0.1.0-shaded.jar -i ..\sample_input.json -f ..\factors.json -o ..\results_java.json
```

또는 Windows 배치 파일을 사용할 수 있습니다:

```powershell
run_java_calc.bat
```

출력: `results_java.json`에 scope별 합계와 항목별 내역이 저장됩니다.

다음 단계 제안:
- PDF에서 추출한 텍스트를 검토하여 정확한 활동 데이터와 배출계수를 `sample_input.json` 및 `factors.json`으로 옮기세요.
- 필요하면 Scope별 상세 매핑(예: 연료 종류, 전력계약 구분, 공급망 항목) 기능을 추가해드리겠습니다.
