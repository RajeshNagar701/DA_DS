Data Science => 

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


======================================================================================

Machine Learning => Branch of AI

	Collecting data & LEARN FROM DATA AND MAKE PREDICTIONS & DECISIONS 
	
	Machine Learning Lifecycle
	
	Data Collection
	Data Cleaning
	Data Preprocessing
	Model Training (By ML algorithm)
	Model Testing
	Prediction   : use trained model to pridict
	
	Overfitting/underfitting
	Model Evalution

Type of Machine Learning 

	1) Supervised Learning => Regression / Classification     
	2) Unsupervised Learning => Clustering / Dimensionality Reduction	
	3) Reinforcement Learning =>  Used in robotics, game-playing agents


	1) SuperVised : Machine learn from labeled data  
	
		Regression 
		    1) simple Linear Regression     expeirence high - salary high  => state line graph
		    2) multi Linear Regression	    Flat price -> bedroom bathroom balcony sqrft => state line graph
		    3) Polynomial Regression        No relationship / Exa:  buy mobile & drink juice => round curve 

		Clasification 
			1) Logistic Regression      classification (0/1 yes/No) spam/not spam 
			2) KNN -> Distance based Learning  
			3) NAIVE BAYES CLASSIFICATION  : conditional => word "offer" spam/not spam  
			4) Decision Tree 	    nested branch => stude pass -> as per study hours	
			5) Random Forest            multiple tree -> combines their predictions to produce a final result

		
	2) Unsupervised : Machine learn from withaout predefined lables
	   Finding Hidden Pattern

		K-Means Clustering
		Hierarchical Clustering
		DBSCAN
	 
	
  

1) Data Preprocessing (Cleaning & convert into Suitable format for ML)
	
	missing value ,isNull, dropna(Remove Mising value), Fillna(Fill null value)
	
	Encoding : convert categorical data in Numerical value
		   pd.get_dummies() convert cate to numeric
			
	Feature Scaling : (In one Range )is the process of converting numerical features into a similar range 	
	Feature Scaling:  Convert numerical values into a common scale.
		Normalization : Min-Max 0 to 1
		Standardization : Uses mean and standard deviation
			

	Feature Selection: Select the most useful columns for machine learning.		
			   x value & y value,

		Correlation : Finds relationships between numerical variables
		SelectKBest  : Selects top K important features
		RFE : Removes less important features recursively
		Feature Importanc: Measures feature contribution in supported models

		k=2     # This tells Python to select only two feature
	
	Outlier Detection: Identify unusually high or low values in a dataset.
		Detect Outlier by : IQR =Q1-Q3  : Interquartile Range
			1. Remove Outliers
			2. Cap Outliers (Capping) 
			3. Transform Data 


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
	
		Split Training and Testing Data
		    test_size=0.2,   # 20% of dataSet for testing 
    		    random_state=42  # you get the same split every time,
                     		     # provided the input data and its order remain unchanged.
		
		

Multiple Linear Regression : predict one continuous 
			   numerical output using two or more 
			   independent variables (features)
			  1 var - more var
	              flat price - 1bhk sqrft bedroom bathroom




Polynomial Regression : predict continuous numerical values
			when the relationship between 
			input and output is nonlinear (No relation between data & output).
			Exa : Mobile purchas & Drink juice

	
	Linear   			VS     		Polynomial 

	Straight-line					Curved relationship
	Uses original features				Creates polynomial features
	Simple equation					Higher-degree equation



Problem In Machine Learning 

	Overfitting                 vs   Underfitting
	training accuracy High   	 training accuracy low
	Testing accuracy  Low		 Testing accuracy  Low
	
	So Good Fit Perfect : MSE: 0.75 between 0 to 1



Model Evaluation : How accurate Model Perform
================
	Regression evaluation metrics:

		• Loss Function. Measures the error for a single training example.
		• Cost Function. Measures the average error across the entire training datase
	
		MAE			Average(MEAN) absolute prediction error
		MSE			Average (MEAN) squared prediction error
		RMSE – 			Root Mean Squared Error
		R² Score		How well a regression model explains variation
	
	
	Clasification evaluation metrics

		Confusion Matrix        Table used to evaluate the performance of a classification model
					TP TN FP FN   True positive/nagative  false positive/nagative

		Accuracy		Correct predictions percentage
		Precision		Correct positive predictions
		Recall			How many actual positives were found
		F1 Score		Balance between precision and recall
	

==========================================================================

Regularization Techniques  :Reduce Model Complexxity and prevent overfitting
==============			    
			    Remove unnecessarily large value / column 
 Reduce : overfitting 
 
	Make panelties to Model & Keep coefficients smaller  / rem
			
			Types of Regularization

			L1(0), Add 0 to feature so coefficients zero.
				remove feature from model
			L2(towards 0), make near 0 
			L1+L2   
	
			
===========================================================================

Classification
============== 
	1) Logistic Regression (Yes/No)(0-1) : solve classification problems/ Pridict Class probablities .
	
		it is primarily used for classification (0/1 yes/No).
	 
		Examples: Email → Spam or Not Spam
		Output is between 0 and 1
	

		Sigmoid Function : Sigmoid Function to convert a numerical 
  				   output into a probability between 0 and 1
			0.3 fail
			0.5 default
  			0.7 pass

		Type of Logistic Regression
			1)Binary Logistic Regression  : e.g. Pass/Fail
			2)Multinomial Logistic Regression : e.g. Red/Blue/Green.
			3)Ordinal Logistic Regression : e.g. Poor/Average/Good/Excellent.

	2) K-NEAREST NEIGHBORS CLASSIFICATION  (KNN) (Yes/No)
		
		predicts the class of a new data point by checking the 
		classes of its nearest neighboring data points.
		
		By : Euclidean Distance (Licidean method)
		Feature Scaling in KNN : distance calculations
		
		k=3 3 near value of distance

	Exa : Barby Movie -> action , drama , comedy 			
		     	
	
	2)NAIVE BAYES CLASSIFICATION : calculates the probability
	 			of an event based on previously available information.
				& conditionally word "Offer".
	
		Bayes' Theorem and predicts a class using probabilities.

		Exa : Detect email spam/Not  "offer" "Free" words  
		
		Class	Probability
		Spam		90%
		Not Spam	10%
		
		GaussianNB       Continuous numerical    Exa: Height, Age
		MultinomialNB    Counts or frequencies   Exa: Word counts
		BernoulliNB	 Binary features (0 or 1)Exa: Word present/absent
	

	3)Decision Trees/One Tree: ML algorithm used for both classification and regression.

		Decision Tree works like a flowchart. 
		It asks questions about input features 
		and follows branches until it reaches a final prediction.
		
		Root Node -> Decision node -> Leaf Node

		Example: Student Pass/Fail Prediction dipend on study hours


		Make group of dataset (split) and make tree by nested & final result get-> 
		Proper selection class (Make proper group of Selection)
			
			=> Gini Impurity : measures how mixed the classes are in a group of data
			=> Entropy : measures the uncertainty or disorder in a dataset.
			=> Information Gain : measures tells us how useful a feature is for separating classes
		
		Pruning : reducing unnecessary branches from a decision tree

	4) Random Forest/ (Multiple Tree) Algorithm : Machine Learning algorithm used for classification and regression.
		
		     =>Creates multiple Decision Trees and combines their predictions to produce a final result.
			
			model = RandomForestClassifier(
    				n_estimators=100, # how many tree
    				max_depth=5,
    				random_state=42
			)
		# Explanation:
			# - n_estimators=100: 	Creates 100 Decision Trees.
			# - max_depth=5: 	Limits each tree's depth.
			# - random_state=42: 	Makes the experiment reproducible.

=============================================================================================================


	partition / boundary thats called Hyperplane

	5)Support Vector Machines (SVM)  : It finds the best boundary that separates different 
					    classes of data.
				
	partition of two group & make margine 

				This boundary is called a Hyperplane
					
				Find Possible Boundaries
					Support Vectors
					High Margin	
		trype : 
			1)Linear SVM   : Straight boundary
			2)Non-Linear SVM  : Flexible boundary


==========================================================================================

improve performance of model

Ensemble Learning : combines multiple Machine Learning models to improve prediction performance.
=================		
		
		Bagging :Models train independently on different samples   =>Random Forest
		Boosting :Models train sequentially to improve errors  => Decistion Tree
	
			 combines multiple weak learners to create a strong predictive model.
			 
			 AdaBoost: combines multiple weak learners to create a strong learner.
			 Gradient Boosting Machine (GBM) :  is an ensemble learning algorithm that builds models sequentially.
			        predict => calculate Errror => Train New Tree => Update Prediction => Repeat Process

		Stacking :Combines predictions using another model => Stacking Classifier
=====================================================================================================


Model Evaluation (Algoritham , ROC/AUC , Cross Validation , Hyperparameter(Setting))
=================	

	Regression evaluation metrics:

		• Loss Function. Measures the error for a single training example.
		• Cost Function. Measures the average error across the entire training datase
	
		MAE			Average(MEAN) absolute prediction error
		MSE			Average (MEAN) squared prediction error
		RMSE – 			Root Mean Squared Error
		R² Score		How well a regression model explains variation
	
	
	Clasification evaluation metrics

		Confusion Matrix        Table used to evaluate the performance of a classification model
					TP TN FP FN   True positive/nagative  false positive/nagative

		Accuracy		Correct predictions percentage
		Precision		Correct positive predictions
		Recall			How many actual positives were found
		F1 Score		Balance between precision and recall
 	


 Graph 
ROC & AUC : graph present of model evalute clasification 

	ROC  0 to 1 (Receiver Operating Characteristic.): 
		    graphical representation used to evaluate how well a classification 
		    model distinguishes between two classes.
	      
	=> Create graph for evaluate
		   curve plot : TPR : True Positive Rate
				FPR : False Positive Rate

		Threshold : used to convert predicted probabilities into class labels.
		  0.5 =>  1
		  0.4 =>  0
		  0.7 =>  1		
		
	AUC	(Area Under the Curve) :  ability of a classification model to distinguish between positive and negative classes 
		    
		AUC ranges between 0 and 1 model 
	
	=> A numerical score for model model to distinguish between positive and negative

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
		

		
	(Setting)
	Hyperparameter : after selecting an algorithm and training a model, 
			we need to improve its performance. 
		
			Example :
				n_neighbors/max_depth/n_estimators	 
				Learning rate : 
				Number of trees
				Maximum tree depth
				Number of neighbors
				Regularization strength

		        
	  		One way is to adjust its settings before training. 
			These settings are called Hyperparameters.
	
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
		K-Means : uses distance calculations


		Hierarchical Clustering : Creates a hierarchy of clusters

						main Group 
				   group1		         group2
			   group.a       group.b          group.a      group.a 
 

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

		
	3) Association Rule Learning : Learning identifies relationships between items in l
				       arge datasets

		Exa: Customers who buy bread often also buy butter

	
		
	
		


	Lenier Regression work
	
	desion tree -> work 
	impuraty
	gini
	infor gain
	
	tuning -> 



	
	


	
