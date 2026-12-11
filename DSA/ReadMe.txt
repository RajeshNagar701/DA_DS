Data Science => 
	collecting data
	cleaning data
	analyzinng data
	data visualization
	prediction & Decision making

DA => COLLECTING DATA & ANALYZING DATA 
ML => LEARNING FROM DATA
DS => PRIDICTION & DECISION MAKING

DS LIFECYCLE
 => Problem Undestading (customer leaving)
 => Data Collect (excel , api , database) customer details,order,feedback	
 => Data Cleaning => Remove/Handel duplicate,missing value,errors
 => EDA => EXPLORATORY DA => STATISTICS,CHART,GRAPH , UNDESTAND PURCHASE MOST


 => FEATURE ENG => CREATE VARIABLE for Analysis and ML  ( CALCULATE TOTAL PURCHASES PER CUSTOMER)
 => MODEL BUILDING => TRAIN MODEL USING DATA PATTERN (Pridict where customer leave)
 => Model Evaluation => check model performace ( accuracy,precision, recall, F1-SCORE )
 => Deployment => Use Trained Model in Real World
 => Monitoring & Maintenance


Machine Learning => Branch of AI
  	LEARN FROM DATA AND MAKE PREDICTIONS & DECISIONS 

Types of Machine Learning
		There are three main types:
		- Supervised Learning
		- Unsupervised Learning
		- Reinforcement Learning

Type of Machine Learning

	1) SuperVised : Machine learn from labeled data
	
		Linear Regression
		Logistic Regression
		Decision Tree
		Random Forest

		
	2) Unsupervised : Machine learn from withaout predefined lables
	   Finding Hidden Pattern

		K-Means Clustering
		Hierarchical Clustering
		DBSCAN
	 
	
   
Machine Learning Lifecycle
	Data Collection
	Data Cleaning
	Data Preprocessing
	Model Training (By ML algorithm)
	Model Testing
	Prediction   : use trained model to pridict
	
	Overfitting/underfitting
	Model Evalution



1) Data Preprocessing (Cleaning & convert into Suitable format for ML)
	
	missing value ,isNull, dropna(Remove Mising value), Fillna(Fill null value)
	
	Encoding : convert categorical data in Numerical value
			
	Feature Scaling: Convert numerical values into a common scale.
		Normalization : Min-Max 0 to 1
		Standardization : Uses mean and standard deviation
		

	Feature Selection: Select the most useful columns for machine learning.
	
		Correlation : Finds relationships between numerical variables
		SelectKBest  : Selects top K important features
		RFE : Removes less important features recursively
		Feature Importanc: Measures feature contribution in supported models


	
	Outlier Detection: Identify unusually high or low values in a dataset.
		IQR =Q1-Q3  : Interquartile Range

		Handel Outliers: 



====================================================================
	
	Full Dataset

	dataset => all data in excel
	features => x input column & y traget output	
	

	=> Training data 80%
	=> Testing Data 20%
	

 Training Data =>
	input
	output
	Linear Regression algotitham 	
	
	model Learns


Simple Linear Regression : supervised machine learning
		    algorithm that predicts 
		    one dependent variable using 
		    one independent variable
                    1 var       - 1 var 
		    experience 	-  salary 


Multiple Linear Regression : predict one continuous 
			   numerical output using two or more 
			   independent variables (features)
			  1 var - more var
	              flat price - 1bhk sqrft bedroom bathroom




Polynomial Regression : predict continuous numerical values
			when the relationship between 
			input and output is nonlinear.

	
	Linear   			VS     		Polynomial 

	Straight-line					Curved relationship
	Uses original features				Creates polynomial features
	Simple equation					Higher-degree equation



Problem In Machine Learning 

	Overfitting                 vs   Underfitting
	training accuracy High   	 training accuracy high
	Testing accuracy  Low		 Testing accuracy  Low
	
	So Good Fit Perfect : MSE: 0.75 between 0 to 1


Standard Scaller : 


Model Evaluation : How accurate Model Perform

	Common evaluation metrics:
	Metric			Purpose
	Accuracy		Correct predictions percentage
	Precision		Correct positive predictions
	Recall			How many actual positives were found
	F1 Score		Balance between precision and recall
	MAE			Average(MEAN) absolute prediction error
	MSE			Average (MEAN) squared prediction error
	RMSE – 			Root Mean Squared Error
	R² Score		How well a regression model explains variation




Regularization Techniques  : Reduce Model Complexxity and prevent overfitting
			    Remove unnecessarily large value  
			    kam vagar ni column hatavi devi 
			
			Types of Regularization
			L1(0), L2(towards 0), L1+L2


Classification 
	1) Logistic Regression (Yes/No)(0-1) : solve classification problems/ Pridict Class probablities .
	
		it is primarily used for classification (0/1 yes/No).
	 
		Examples: Email → Spam or Not Spam
		Output is between 0 and 1
	

		Sigmoid Function : Sigmoid Function to convert a numerical 
  				   output into a probability between 0 and 1

		Type of Logistic Regression
			1)Binary Logistic Regression  : e.g. Pass/Fail
			2)Multinomial Logistic Regression : e.g. Red/Blue/Green.
			3)Ordinal Logistic Regression : e.g. Poor/Average/Good/Excellent.

	2) K-NEAREST NEIGHBORS CLASSIFICATION  (KNN)
		predicts the class of a new data point by checking the 
		classes of its nearest neighboring data points.
		
		Feature Scaling in KNN : distance calculations
	
		
	
	2)NAIVE BAYES CLASSIFICATION : calculates the probability
	 			of an event based on previously available information.
				& conditionally word "Offer".

		Exa : Detect email spam/Not  "offer" "Free" words  

		
		GaussianNB       Continuous numerical    Exa: Height, Age
		MultinomialNB    Counts or frequencies   Exa: Word counts
		BernoulliNB	 Binary features         Exa: Word present/absent
	

	3)Decision Trees/One Tree: ML algorithm used for both classification and regression.

		Decision Tree works like a flowchart. It asks questions about input
		features and follows branches until it reaches a final prediction.
		
		Example: Student Pass/Fail Prediction dipend on study hours

		Make group of dataset (split) and make tree by nested & final result get-> 
	
		Proper selection class (Make proper group of Selection)
			=> Gini Impurity : measures how mixed the classes are in a group of data
			=> Entropy : measures the uncertainty or disorder in a dataset.
		
			Information Gain : measures tells us how useful a feature is for separating classes
	
	4) Random Forest/ (Multiple Tree) Algorithm : Machine Learning algorithm used for classification and regression.
		creates multiple Decision Trees and combines their predictions to produce a final result.
			


	5)Support Vector Machines (SVM)  : It finds the best boundary that separates different 
					    classes of data.

				This boundary is called a Hyperplane
					Find Possible Boundaries
					Support Vectors
					Margin	
		trype : 
			1)Linear SVM   : Straight boundary
			2)Non-Linear SVM  : Flexible boundary


Ensemble Learning : combines multiple Machine Learning models to improve prediction performance.

		
		Bagging :Models train independently on different samples   =>Random Forest
		Boosting :Models train sequentially to improve errors  => 
			 
			 AdaBoost: combines multiple weak learners to create a strong learner.
			 Gradient Boosting Machine (GBM) :  is an ensemble learning algorithm that builds models sequentially.
			        predict => calculate Errror => Train New Tree => Update Prediction => Repeat Process

		Stacking :Combines predictions using another model => Stacking Classifier
	
Model Evaluation 

Classification Evaluation Metrics : we need to check how well it predicts the correct class.
			model makes predictions, but how do we know whether those predictions are correct?	 

	Common evaluation metrics:
	Metric			Purpose : table used to evaluate the performance
	Accuracy		Measures correctness of positive predictions
	Precision		Measures how many actual positives are found

	Recall			How many actual positives were found
	
	F1 Score 		Balance between precision and recall
	MAE			Average(MEAN) absolute prediction error
	MSE			Average (MEAN) squared prediction error
	RMSE – 			Root Mean Squared Error
	R² Score		How well a regression model explains variation
 	


	ROC & AUC : 

	ROC 	   (Receiver Operating Characteristic.): graphical representation used to evaluate how well a classification 
		    model distinguishes between two classes.
	           => A graph
		   curve plot : TPR : True Positive Rate
				FPR : Lalse Positive Rate

		Threshold : used to convert predicted probabilities into class labels.
		  0.5 =>  1
		  0.4 =>  0
		  0.7 =>  1		
		
	AUC	    (Area Under the Curve) :  ability of a classification model to distinguish between positive and negative classes 
		    AUC ranges between 0 and 1.	
		     => A numerical scor

		    0.90 – 1.00   Excellent
		    0.80 – 0.90   Good
		    0.70 – 0.80   Fair
		    0.50 – 0.60   Very poor / close to random
	

	Cross-Validation : What if our model performs well on one test dataset but 
			   poorly on another dataset?
			   
			   This is where Cross-Validation becomes useful.
			   model performs consistently or not.
	
		Types of Cross-Validation: 
			K-Fold Cross-Validation : divides the dataset into K equal
			Stratified K-Fold  : same class distribution in every fold
			Leave-One-Out Cross-Validation (LOOCV) : only one record is used for testing,
			Repeated K-Fold Cross-Validation  : 5 fold * 3 tiem repeat = 15 Total model evaluations
			Time Series Cross-Validation : data is arranged chronologically
		

	
	Hyperparameter :after selecting an algorithm and training a model, 
			we need to improve its performance. 
		        One way is to adjust its settings before training. These settings are called Hyperparameters.
	
			This setting available in every evalution method knn,decision tree etc.. 
	


Time Series Analysis :(Time/date matter in Dataset) statistical technique used to analyze data collected over a period of time 
		       and identify patterns to predict future values.
			
                       Stock,Weather,electricity use etc.. Prediction
			
		       Exa : sales Increase
	
		       trend : sales Increes every Year
		       Seasonality : ice-creame sales increase in summer, 
		       Cyclic Pattern : economic grouch and recession, 
		       Noise => unexpected, sudden , Random grouch changes 	
			
	Stationarity : Stationarity is one of the most important concepts in ARIMA.
		Stationary : Mean and variance approximately stable
		Non-Stationary : Mean or variance changes over time.		

	What is ARIMA : Forecasting model
		A – AutoRegressive : Previous values
		I – Integrated : Stationarity
		MA – Moving Average  : Past errors


	
Feature Engineering  : ( Creating useful input features )
			process of creating new input variables (features) from existing data to 
		       improve Machine Learning model performance
	


=================================================================================================

Unsupervised ML:  branch of Artificial Intelligence that allows 
		  computers to learn patterns from data & Pridict
		  Learns Hidden patterns from unlabeled data

	Examples: 
	1) Clustering  : means dividing data into groups based on similarity.
		      
		K-Means : Divides data into K clusters
		K-Means uses distance calculations


		Hierarchical Clustering : Creates a hierarchy of clusters

		DBSCAN : 	Groups dense regions and identifies noise points
				Detecting unusual banking transactions.

			core point
			border point
			noise point => noise point detection



		Mean Shift : 		  Finds dense regions using moving windows


	2) Dimensionality Reduction : 
		reducing the number of input features while preserving as much useful information 
		as possible.

		Two major approaches.
			Feature Selection :chooses important features from the original dataset
			Feature Extraction : creates new features using the original features
		
		Common techniques:
			PCA – Principal Component Analysis
			      statistical technique used to reduce the number of dimensions while preserving as much variance in the data as possible
				
				

			t-SNE – t-Distributed Stochastic Neighbor Embedding
			UMAP – Uniform Manifold Approximation and Projection
	

	CLUSTERING EVALUATION

		
	3) Association Rule Learning : Learning identifies relationships between items in large datasets
		Exa: Customers who buy bread often also buy butter

	
	
	
		