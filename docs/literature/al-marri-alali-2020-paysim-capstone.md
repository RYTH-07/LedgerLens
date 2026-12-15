# Al Marri and AlAli (2020): Financial Fraud Detection using Machine Learning Techniques

- Citation: RIT master's capstone, May 2020.
- Data: PaySim, a synthetic mobile-payments dataset (about 6 million rows). Not IBM AML.
- Method: Logistic Regression vs Random Forest; undersampling for the linear model.
- Result: Random Forest about 100% precision and 99.8% recall on test; Logistic Regression about 90% and 52%.
- Weakness: the authors describe the classes as well separated; one balance feature carries about 0.44 of the importance. Near-perfect scores on a simulated dataset do not show the method works on real data. We must not compare our numbers with theirs.
- What we use: background that tree models beat linear models on tabular fraud data, and that accuracy misleads (use recall and precision). Their limitations section says unsupervised methods were out of scope because labels are scarce, which supports our unsupervised track and the upload use case.
