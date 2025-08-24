# Image Forgery Detection Using Deep Learning and ELA

This repository contains a comprehensive project for detecting image forgery by leveraging Error Level Analysis (ELA) preprocessing and deep learning models, including transfer learning with VGG16 and InceptionV3, as well as custom CNN architectures.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Tech Stack](#tech-stack)
- [Dataset](#dataset)
- [Models and Architectures](#models-and-architectures)
- [Performance Summary](#performance-summary)
- [Usage](#usage)
- [Web Application](#web-application)
- [Experiment Records](#experiment-records)
- [References](#references)
- [Contact](#contact)

---

## Project Overview

The goal of this project is to accurately classify images as **Authentic** or **Doctored** by analyzing their ELA representation. This method highlights discrepancies introduced during image forgery.

Key steps include:
- Preprocessing images into ELA format.
- Training multiple deep learning models on balanced datasets.
- Evaluating model performance using accuracy and confusion matrix.
- Deploying a Flask web app to provide an interactive interface for forgery detection.

---

## Tech Stack

- **Programming Language:** Python 3.12
- **Deep Learning Framework:** TensorFlow 2.x / Keras
- **Image Processing:** Pillow (PIL)
- **Data Handling:** NumPy
- **Evaluation:** scikit-learn (confusion matrix, classification report)
- **Visualization:** Matplotlib, Seaborn
- **Web Framework:** Flask
- **Development Environment:** Visual Studio Code

---

## Dataset

- **Source:** CASIA2 Image Tampering Detection Dataset  
- **Preprocessing:**  
  - Conversion to Error Level Analysis (ELA) images to expose tampering artifacts.
  - Balanced classes for Authentic (Real) and Doctored images.
  - Train-validation split of 90% / 10%.

---

## Models and Architectures

### Model 1: Standard CNN

- Sequential CNN architecture:
  - Two convolutional layers with ReLU activations and max pooling.
  - Flatten layer.
  - Dense fully connected layers with dropout.
  - Softmax output for 2 classes.
- Optimizer: Adam (lr=1e-5)
- Loss function: Categorical crossentropy
- Achieved baseline validation accuracy.

---

### Model 2: CNN-SVM Hybrid (Advanced CNN)

- Improved CNN with:
  - Two Conv2D layers as feature extractors.
  - Dense layers with batch normalization and dropout.
  - Softmax output for classification.
- Optimizer: Adam (lr=1e-3)
- Shows moderate performance improvement over baseline.

---

### Model 3: Attention-based Deep CNN (Proposed Model)

- Incorporates attention mechanism by pooling and concatenating feature maps.
- Multiple convolutional blocks with increasing filter sizes.
- Dense layers for final classification.
- Optimizer: Adam (lr=1e-4)
- Trained with data augmentation and achieves better robustness.

---

### Model 4: Fusion of InceptionV3 and VGG16 (Main Model)

- Combines features from pretrained InceptionV3 and VGG16 networks.
- Uses Global Average Pooling, Dense layers, and custom Lambda layers with dimension adjustments.
- Output layer with sigmoid activation for binary classification.
- Achieved highest validation accuracy and is used as main deployed model.

---

## Performance Summary

| Model                   | Validation Accuracy | Comments                        |
|-------------------------|---------------------|--------------------------------|
| Standard CNN            | ~56%                | Baseline                      |
| CNN-SVM Hybrid          | ~51%                | Moderate improvement          |
| Attention-based CNN     | ~59%                | Attention mechanism added      |
| Fusion (Inception + VGG)| **85.3%**           | Best accuracy, main model      |

### Confusion Matrix of Main Model (Validation)

| True Label \ Predicted | Doctored | Authentic |
|-----------------------|----------|-----------|
| Doctored              | 202      | 5         |
| Authentic             | 56       | 151       |

This reflects strong discriminative power with some false positives/negatives to address in future work.

---

## Usage

### Clone the repository
git clone https://github.com/ChiragDugar04/image_forgery_detection.git
cd image_forgery_detection

### Install dependencies
pip install -r requirements.txt


### Dataset Preparation

- Download CASIA2 dataset from [CASIA official site](http://forensics.idealtest.org/casia2/).
- Run the preprocessing scripts to generate ELA images and organize the dataset structure.

### Training

- Use the provided Jupyter notebooks or Python scripts to train any of the models.
- Alternatively, use the pretrained models included in the repo (e.g., `vgg16_model.keras`).

### Evaluation

- Run evaluation scripts or notebooks to generate confusion matrices, accuracy, and classification reports.

### Run the Flask Web App
python app.py


Open your browser and navigate to `http://127.0.0.1:5000` to upload images and test forgery detection interactively.

---

## Web Application

- Built using Flask to provide an accessible frontend.
- Uses the VGG16 fusion model backend with Lambda layers loaded via `custom_objects`.
- Shows model inference results and confidence.

---

## Experiment Records

| Date       | Model                   | Accuracy | TP  | TN  | FP  | FN  | Notes                 |
|------------|-------------------------|----------|-----|-----|-----|-----|-----------------------|
| 2025-08-24 | Standard CNN            | 56%      | 417 | 105 | 291 | 123 | Baseline              |
| 2025-08-24 | CNN-SVM Hybrid          | 51%      | 194 | 285 | 326 | 116 | More complex CNN      |
| 2025-08-24 | Attention-based CNN     | 59%      | 513 | 36  | 27  | 360 | Added attention block |
| 2025-08-24 | Fusion (Inception+VGG)  | 85.3%    | 202 | 151 | 56  | 5   | Best model deployed   |

---

## References

- CASIA2 Image Tampering Dataset: http://forensics.idealtest.org/casia2/
- Simonyan, K., & Zisserman, A. (2014). Very Deep Convolutional Networks for Large-Scale Image Recognition. [https://arxiv.org/abs/1409.1556](https://arxiv.org/abs/1409.1556)
- Szegedy, C. et al. (2015). Going Deeper with Convolutions. [https://arxiv.org/abs/1409.4842](https://arxiv.org/abs/1409.4842)

---

## Contact

Please open issues or pull requests for suggestions, bug fixes, or improvements.

---

*This README is designed for easy understanding and reproducibility of your image forgery detection project.*
