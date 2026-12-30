# Appendix. Comparing and choosing algorithms

A central skill in machine learning is recognizing which problems fit each algorithm. Knowing the formulas alone is insufficient.

| Algorithm            | Learning type        | Main idea                  | Important limitation                         |
| ------------------- | ------------------ | -------------------------- | ----------------------------------- |
| Linear Regression   | Supervised          | Minimize squared error      | Sensitive to outliers                  |
| Logistic Regression | Supervised          | Estimate class probabilities          | Linear boundary in feature space         |
| Perceptron          | Supervised          | Correct weights for misclassified examples | May fail to converge on nonseparable data |
| LDA                 | Supervised          | Maximize class separation  | Limited discriminant directions        |
| PCA                 | Unsupervised         | Maximize variance        | Can discard class information    |
| Decision Tree       | Supervised          | Reduce node impurity        | Overfitting and high variance            |
| Naive Bayes         | Supervised          | Bayes’ theorem                   | Conditional independence assumption                    |
| GMM                 | Usually unsupervised | Probabilistic mixture model    | Sensitive to initialization            |
| K-means             | Unsupervised         | Minimize distances to centroids  | Restrictive cluster geometry               |
| HAC                 | Unsupervised         | Hierarchical merging | Computational cost                      |
| Random Forest       | Supervised          | Combine diverse trees       | Difficult to interpret                       |
| AdaBoost            | Supervised          | Focus on misclassified examples  | Sensitive to noise                      |
| KNN                 | Supervised          | Local similarity      | Curse of dimensionality and prediction cost        |
| SVM                 | Supervised          | Maximize margin          | Kernel and hyperparameter tuning           |
| Q-learning          | Reinforcement             | Learn optimal action values     | Requires sufficient exploration and experience         |
| SARSA               | Reinforcement             | Learn values under the current policy    | Depends on the behavior policy             |

## How the course topics connect

The source mentions a review map that groups topics for study and allows methods to belong to several groups. The map is absent from the supplied Markdown.

## References

**Primary source:** Sixteen sets of machine learning lecture slides by Dr. Omid Sojoudi, Islamic Azad University, Qazvin.

References recommended by the instructor:

1. C. M. Bishop, *Pattern Recognition and Machine Learning*, Springer, 2006.
2. T. Mitchell, *Machine Learning*, 1998, as listed in the instructor’s bibliography.
3. E. Alpaydin, *Introduction to Machine Learning*, MIT Press, 2014.
4. Professor Ng’s lecture slides.
