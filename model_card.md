# Model Card

For additional information see the Model Card paper:
https://arxiv.org/pdf/1810.03993.pdf

## Model Details

This model was developed by Jackeline Escamilla as part of
the WGU/Udacity Machine Learning DevOps project. It uses a
Random Forest Classifier implemented with scikit-learn.
The model consists of 100 decision trees and uses a random
state of 42 to support reproducibility.

## Intended Use

The model is intended to predict whether an individual's
annual income is greater than $50,000 or less than or equal
to $50,000 based on demographic and employment information.

This model is intended for educational purposes and to
demonstrate machine learning training, evaluation, testing,
and deployment using FastAPI. It is not intended for
real-world employment, lending, or eligibility decisions.

## Training Data

The model was trained using publicly available Census Bureau
income data provided in the census.csv dataset.

The complete dataset contains 32,561 records and 15 columns,
including 14 input features and one target variable.

An 80/20 stratified train-test split was performed using a
random state of 42. The training dataset contains 26,048
records.

Categorical features were transformed using OneHotEncoder,
and the salary target was transformed using LabelBinarizer.
Missing information represented by question marks was
retained as a categorical value.

## Evaluation Data

The evaluation dataset consists of 6,513 records representing
approximately 20 percent of the original dataset.

The evaluation data was processed using the encoder and
label binarizer fitted on the training data.

Model performance was evaluated on the complete test dataset
and across unique values of the eight categorical features.
Categorical slice results are recorded in slice_output.txt.

## Metrics

The model was evaluated using precision, recall, and F1 score.

The following results were obtained on the test dataset:

- Precision: 0.7353 (73.53%)
- Recall: 0.6378 (63.78%)
- F1 Score: 0.6831 (68.31%)

Precision measures the proportion of positive predictions
that were correct. Recall measures the proportion of actual
positive cases correctly identified by the model. The F1
score provides a balance between precision and recall.

## Ethical Considerations

The dataset includes sensitive demographic attributes such
as race, sex, age, and native country. These features may
reflect historical socioeconomic inequalities and introduce
bias into model predictions.

Performance may vary across demographic and employment
groups. The model should not be used to make consequential
decisions about individuals without additional fairness
evaluation and appropriate safeguards.

## Caveats and Recommendations

The dataset is imbalanced, with approximately 75.92 percent
of records belonging to the lower-income category.

Some categorical slices contain very few records, making
their performance metrics unreliable. For example, the
Never-worked and Without-pay categories each contain only
one evaluation record.

The model also has lower performance on some categories,
including records with unknown workclass values.

Future improvements could include hyperparameter tuning,
cross-validation, additional fairness assessments, improved
handling of missing information, and evaluation using more
recent and representative data.
