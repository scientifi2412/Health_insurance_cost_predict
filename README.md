# Health Insurance Cost Predictor

A Streamlit demo that estimates an annual health-insurance premium in Indian
rupees from an applicant's profile. It uses pre-trained regression models and
scalers stored in `artifacts/`; running the dashboard does not require the
training notebooks or source spreadsheets.

> **Important:** This is an educational estimate, not an insurer's quote or
> medical, financial, or insurance advice. Do not use it to make real coverage
> decisions or enter real personal or health information.

## Why use it?

- Enter applicant, coverage, and health-profile details in one dashboard.
- Review an estimated annual premium and a summary of the submitted profile.
- Run the pre-trained models locally without setting up a database or API.

## Get started

### Requirements

- Python installed and available on your `PATH`
- The pinned packages in [`requirements.txt`](./requirements.txt)
- The four model and scaler artifacts in [`artifacts/`](./artifacts/)

### Install and run

From the project directory, create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

On macOS or Linux, activate it with:

```sh
source .venv/bin/activate
```

Install dependencies and launch the app:

```sh
python -m pip install -r requirements.txt
python -m streamlit run main.py
```

Streamlit prints a local URL in the terminal. Open that URL in your browser,
complete the applicant and health sections, then select **Estimate Annual
Premium**.

### Run tests

With the virtual environment activated:

```sh
python -m unittest discover -s tests -v
```

The focused tests are in [`tests/test_prediction_helper.py`](./tests/test_prediction_helper.py).
They mock model-artifact loading and check selected input preprocessing
behavior; they do not verify model accuracy or compatibility of the saved
artifacts.

## Project structure

| Path | Purpose |
| --- | --- |
| [`main.py`](./main.py) | Streamlit dashboard, input form, and estimate summary |
| [`prediction_helper.py`](./prediction_helper.py) | Encodes inputs, scales features, and calls a saved model |
| [`artifacts/`](./artifacts/) | Saved model and scaler files required at runtime |
| [`requirements.txt`](./requirements.txt) | Pinned Python dependencies |
| [`tests/`](./tests/) | Focused unit tests for input preprocessing |

Optional local notebooks cover data segmentation and model experiments. They
may expect Excel workbooks such as `premiums.xlsx`, `premium_rest.xlsx`, and
`premium_young.xlsx`. These files are not needed to run the dashboard; only
publish training data if you have permission to share it.

## Model and dependency notes

The prediction helper currently selects `model_young` for every age, while it
chooses the scaler based on whether the applicant is 25 or younger. Confirm
that this routing is intended before using or publishing predictions.

Dependencies are pinned to support reproducibility with the saved artifacts.
Upgrade them deliberately, especially scikit-learn, and validate or regenerate
the serialized models and scalers before deploying with changed versions.

Only load model and scaler files from a trusted source. The artifacts use
Python serialization through `joblib`; loading an untrusted artifact can
execute code.

## Help

- Report a bug or ask a project question in
  [GitHub Issues](https://github.com/scientifi2412/Health_insurance_cost_predict/issues).
- For Streamlit usage and configuration, see the
  [Streamlit documentation](https://docs.streamlit.io/).
- For project behavior and setup, start with this README and the source files
  linked in [Project structure](#project-structure).

## Maintainers and contributions

The project is published under the
[scientifi2412 GitHub account](https://github.com/scientifi2412). See the
[repository contributors](https://github.com/scientifi2412/Health_insurance_cost_predict/graphs/contributors)
for contribution history; no individual maintainer list is included here.

Contributions are welcome: open an issue to discuss a change, then submit a
focused pull request with relevant tests and documentation updates. Please do
not include private applicant data or untrusted serialized model files.

There is currently no `CONTRIBUTING.md` or `LICENSE` file in the project.
Contact the maintainer about contribution or reuse terms before redistributing
the project.
