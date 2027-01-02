![RoadVision banner](assets/images/banner.jpg)

# RoadVision · Traffic sign classification

**Explore how machines recognize the road.**

Artificial Intelligence / Computer vision · JIT ACM Student Chapter · 15 Days Dev Challenge 2026  
25 December 2026 – 8 January 2027

[Overview](#overview) · [Setup](#setup) · [Usage](#usage) · [Algorithm](#algorithm) · [Architecture](#architecture) · [Inputs](#inputs) · [Evaluation](#evaluation) · [Notebook](#notebook) · [Testing](#testing) · [Troubleshooting](#troubleshooting) · [Contributing](#contributing) · [References](#references)

## Overview

Can a compact CNN identify a cropped sign across changes in scale and illumination? Inspect class balance, fit convolution filters and test on unseen signs.

This local lab is designed for engineering students studying computer vision. The goal is to trace one input from its original representation to an interpretable result and reproduce the experiment on a laptop.

## Setup

Use a modern 64-bit CPU and Python 3.11. As a planning estimate allow 8–16 GB of system RAM. This is a working allowance, not a measured minimum. No GPU or API key is required. Internet access is needed for the initial package installation. Reserve several GB for TensorFlow, archives, prepared frames and training. Use a 64-bit CPU supported by TensorFlow.

Fork [jitacm/15-days-dev-artificial-intelligence](https://github.com/jitacm/15-days-dev-artificial-intelligence). Replace YOUR-USERNAME with your GitHub account. From a fork use the following commands. If using the ZIP, extract it and start at the final cd line from the folder containing the five projects.

```sh
git clone https://github.com/YOUR-USERNAME/15-days-dev-artificial-intelligence.git
cd 15-days-dev-artificial-intelligence
cd RoadVision
```

Use a separate Python 3.11 environment in this directory. Check that python resolves to 3.11 before creating it.

```sh
python -m venv .venv
```

|Shell|Activation|
|---|---|
|Windows PowerShell|`.venv\Scripts\Activate.ps1`|
|Windows Command Prompt|`.venv\Scripts\activate.bat`|
|macOS or Linux|`source .venv/bin/activate`|


The following full experiment downloads the images and replaces the bundled model. To keep the bundled model skip python train.py. For image recognition alone you can also skip python prepare_data.py.

```sh
python -m pip install -r requirements.txt
python prepare_data.py
python train.py
python -m streamlit run app.py
```

## Usage

**Workspace** · Overview → Recognize Sign → Dataset Explorer → Training → Evaluation → About

Use Recognize Sign to drop a tightly cropped PNG, JPEG or PPM. Compare previews and press Predict to see the strongest three scores. To inspect source images, prepare the dataset, choose Dataset Explorer and select Stop. Training replaces the local model. Evaluation computes metrics on the official test frames.

## Algorithm

Softmax divides each exponentiated logit by the sum across classes. Cross entropy for the true class is $-\log p$. At p = 0.8 the loss is 0.223. Convolutions learn local patterns and pooling shrinks spatial resolution.

### Initialization and training

The supplied models/sign.keras and sign.json contain the trained network and measured history. For recognition alone launch Streamlit directly. The full setup below regenerates both files. Seed 42 initializes 16 and 32 filter ReLU stages with max pooling, then Flatten, 64 dense units, 0.3 dropout and 12 softmax outputs. Adam minimizes sparse categorical cross entropy for six epochs at batch size 64. The training page allows alternate batches and epochs. Local CPU libraries can change the last digits.

## Architecture

The app starts from app.py. The sidebar selects a view on each rerun. Streamlit retains widget or run state in the current session and caches reusable data or models. Restart after editing source data.

```mermaid
flowchart TD
    A0["Official tracks"] --> A1["RGB tensors"]
    A1["RGB tensors"] --> A2["CNN fitting"]
    A2["CNN fitting"] --> A3["Keras model"]
    A3["Keras model"] --> A4["Test predictions"]
```

### Dependencies

|Package and compatible versions|Role|
|---|---|
|numpy>=1.26,<2.2|Numerical arrays and reproducible computations|
|matplotlib>=3.8,<4|Notebook figures|
|pytest>=8,<10|Automated checks|
|notebook>=7,<8|Interactive experiments|
|streamlit>=1.52,<2|Local web interface and session state|
|pandas>=2.2,<3|Tabular inputs and analysis|
|pillow>=10|Local image loading|
|plotly>=5.24,<7|Interactive plots|
|scikit-learn>=1.5,<1.9|Statistical estimators or evaluation metrics|
|tensorflow==2.20.0|Keras training and inference|
|opencv-python-headless==4.11.0.86|Image resizing|
|seaborn>=0.13|Statistical heatmaps|

### Directory and file guide

All paths are relative to RoadVision/. The table lists the shipped files.

|Path|Responsibility|
|---|---|
|.gitignore|Excludes transient environments, logs and run outputs|
|.streamlit/config.toml|Application and sidebar colors|
|CONTRIBUTING.md|Development and review conventions|
|README.md|Usage or input reference|
|app.py|Launch the RoadVision Streamlit interface from the project directory.|
|assets/icons/favicon.png|Window or tab icon|
|assets/images/banner.jpg|Documentation panorama|
|assets/images/empty.jpg|Contextual illustration|
|assets/images/hero.jpg|Introductory artwork|
|assets/logo.svg|Local vector brand mark|
|assets/style.css|Typography, interaction states and spacing|
|data/README.md|Usage or input reference|
|data/class_names.json|Ordered GTSRB ID and label mapping|
|main.py|Print test metrics after training.|
|models/sign.json|Six measured training and validation epochs|
|models/sign.keras|Trained classifier with weights|
|notebooks/RoadVision.ipynb|Executable teaching experiment|
|prepare_data.py|Read official archives in place and group sequences before validation.|
|requirements.txt|Runtime, notebook and testing dependencies|
|src/__init__.py|Explore how machines recognize the road.|
|src/cnn_model.py|Build a compact classifier from scratch.|
|src/data_loader.py|Map benchmark IDs to consecutive softmax positions.|
|src/evaluation.py|Compute macro scores on the official test portion.|
|src/prediction.py|Infer scores from a local training run.|
|src/preprocessing.py|Decode, resize and scale both uploads and benchmark frames.|
|src/visualization.py|Render workspace controls, result summaries and contextual guidance.|
|tests/test_prediction.py|Checks mapping, output, encoding|
|tests/test_preprocessing.py|Checks resize, scale, gray, invalid, shape|
|train.py|Train on split zero and monitor split one.|

## Inputs

[German Traffic Sign Recognition Benchmark](https://benchmark.ini.rub.de/gtsrb_dataset.html) by Stallkamp, Schlipsing, Salmen and Igel, IJCNN 2011. The [official ERDA archive](https://sid.erda.dk/public/archives/daaeac0d7ce1152aea9b61d9f1e19370/published-archive.html) supplies Final Training Images, Final Test Images and Final Test GT. No general redistribution licence was verified. Obtain the images directly for educational research and consult the provider's conditions before sharing. No benchmark frames are bundled.

Run `python prepare_data.py` once with internet access. About 349 MiB of ZIPs remain unchanged in data/raw. For offline preparation place the three original GTSRB_Final_*.zip files there. The script reads PPM files, takes the parent class ID for training and joins test annotations by Filename and ClassId. Other annotation fields describe Width, Height and ROI corner coordinates X1, Y1, X2, Y2 in pixels. The full crop including its border is used. Track prefixes group physical signs within class. Seed 42 shuffles sorted track IDs per class, holding about one fifth for validation.

|Class ID|Label|Train|Validation|Test|
|---|---|---:|---:|---:|
|0|20 km/h|180|30|60|
|1|30 km/h|1770|450|720|
|2|50 km/h|1800|450|750|
|3|60 km/h|1140|270|450|
|4|80 km/h|1590|390|660|
|13|Yield|1740|420|720|
|14|Stop|630|150|270|
|17|No entry|900|210|360|
|18|General caution|960|240|390|
|25|Road work|1200|300|480|
|27|Pedestrians|180|60|60|
|38|Keep right|1650|420|690|

The resulting frames.npz contains 22,740 records in three arrays. x holds unsigned 32 × 32 × 3 RGB bytes resized by area interpolation. y holds the integer target index in class_names.json order. split uses 0 for training (13,740), 1 for validation (3,390) and 2 for official testing (5,610). For example, original ID 14 maps to y = 6. Training and inference divide bytes by 255. Rare signs have fewer independent tracks. Decorative artwork never enters these arrays.

See the [standalone input reference](data/README.md). Generated illustrations in assets are decorative and excluded from all learning and evaluation.

## Evaluation

Run from the activated project directory after setup.

```sh
python main.py
```

Precision = TP / (TP + FP), recall = TP / (TP + FN), F1 = 2PR / (P + R). Zero denominators return zero. Matrix rows are ground truth and columns are predictions.

The included run achieved 95.63% accuracy and 0.899 macro F1 over 5,610 test signs. Accuracy is correct decisions divided by all test images. Macro averaging weights each class equally. In the 20 km/h row, only 28 of 60 were correct. Aggregate accuracy hides this weakness.

## Notebook

Run `python -m jupyter notebook` in the activated environment. Open [the experiment](notebooks/RoadVision.ipynb), select the environment's Python kernel, restart and run the cells in order. The first cell resolves imports from the project root or notebooks folder. Figures are calculated at runtime.

Run python prepare_data.py first. Class tracks stay together in validation. Use byte RGB frames scaled by 255. This three-epoch notebook experiment keeps the saved application weights untouched. Compare per-class errors against support.

## Testing

Run `python -m pytest` from RoadVision/. These automated checks use local inputs. The manual checklist below describes expected behavior. Restore defaults between independent cases.

|ID|Check|Input or action|Expected observation|
|---|---|---|---|
|T01|Launch|Bundled weights|Saved CNN indicator|
|T02|No cache|Open Training before setup|Preparation advice|
|T03|Prepare|Three archives|22740 frames|
|T04|Explore|Stop|Training preview|
|T05|Resize|Grayscale PNG|RGB preview|
|T06|Validate|Broken JPEG|Error message|
|T07|Upload|Cropped sign|Two previews|
|T08|Predict|Valid image|Three ordered scores|
|T09|Reject|Oversized dimensions|Size warning|
|T10|Train|One epoch in disposable copy|History saved|
|T11|Evaluate|Prepared data|12 by 12 matrix|
|T12|Reload|Reopen app|Saved model available|

## Troubleshooting

- Check `python --version` and `python -m pip --version` in the active shell. For missing packages reinstall with the requirements command. Use a fresh local environment if dependencies conflict.
- Launch from the folder containing this README. Preserve file names, case and relative paths. After data errors recover the original files from a clean copy.
- Close other notebooks if memory is tight. Restart the process to clear in-memory state. Load only trusted local artifacts.
- For broken downloads remove only the damaged ZIP from data/raw before preparing again. Keep class_names.json in the original order. If a Keras load fails regenerate with python train.py using the pinned version.

## Responsible use

The classifier only knows twelve German sign categories. Softmax can favor a wrong class even for an unrelated object. Never rely on this educational exercise for driving. Use non-sensitive examples. Remove identifying details from shared outputs, notebook cells and screenshots. Results describe only the configured experiment.

## Contributing

Stop the app or open a second activated shell in the project folder. Start a branch before editing. Inspect the staged diff for generated data and secrets.

```sh
git switch -c work/short-description
python -m pytest
git add -p
git diff --cached
git commit -m "Describe the verified behavior change"
git push -u origin HEAD
```

Stage any intended new files explicitly by path. Open a pull request from the pushed branch to the upstream repository. **The pull request is the submission.**

See [CONTRIBUTING.md](CONTRIBUTING.md) for development conventions, evidence and review practices.

## References

[Benchmark archive](https://sid.erda.dk/public/archives/daaeac0d7ce1152aea9b61d9f1e19370/published-archive.html) · [Keras convolutional example](https://keras.io/examples/vision/mnist_convnet/) · [Python 3.11](https://docs.python.org/3.11/) · [Jupyter](https://jupyter.org/)

### Acknowledgements

Thanks to the JIT ACM Student Chapter, the maintainers of the libraries listed above and the benchmark creators credited in Inputs.
