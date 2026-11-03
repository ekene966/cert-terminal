"""AWS AI Practitioner scenario batch. Original. Wrong options are 'text|reason'."""
from qlib import Q
def S(dom,obj,q,c,w,why,**kw):
    Q(dom,obj,q,c,[tuple(x.split("|",1)) for x in w],why,**kw)
F="AIF-Fund";G="AIF-GenAI";M="AIF-FM";R="AIF-RAI";V="AIF-Gov"
S(F,"1.1","A bank wants a system that flags unusual card transactions by learning from past labelled fraud cases. Which approach is this?",
 "Supervised machine learning",["Unsupervised clustering with no labels|Labels exist in this case.","Reinforcement learning with rewards|There is no agent acting in an environment.","A rule table written by hand|It does not learn from data."],
 "Learning from labelled examples is supervised learning.")
S(F,"1.2","A retailer wants to group customers into segments without predefined labels. Which technique fits BEST?",
 "Clustering, an unsupervised method",["Classification with known classes|Classes are not defined.","Regression to predict a price|The goal is grouping, not a number.","Binary labelling by hand|It is not learning from data."],
 "Clustering finds natural groups in unlabelled data.")
S(F,"1.3","A support-ticket classifier worked well at launch, but a year later it mislabels many tickets because customers now describe problems with new product names. Which action BEST fixes this?",
 "Retrain the model on recent, relabelled tickets",["Raise the temperature setting|This adds randomness, not new knowledge.","Delete the model and stop classifying|This removes the capability.","Add more servers for the same model|Capacity does not correct outdated knowledge."],
 "Models drift as data changes; retraining on current data restores accuracy.")
S(G,"2.1","A company wants to draft marketing text and summarise documents with minimal custom training. Which technology is MOST suitable?",
 "A generative AI foundation model",["A linear regression model|It predicts numbers.","A k-means clustering model|It groups data.","A rules engine|It cannot generate fluent text."],
 "Foundation models generate and summarise text from prompts.")
S(G,"2.2","A team wants an LLM to answer questions using the company's own current documents without retraining. Which approach is BEST?",
 "Retrieval Augmented Generation",["Training a model from scratch|It is costly and slow.","Increasing the temperature|It adds randomness, not knowledge.","Disabling the prompt|It removes instructions."],
 "RAG supplies relevant documents to the model at answer time.")
S(G,"2.3","An analyst wants more deterministic, consistent answers from an LLM. Which inference setting should be lowered?",
 "Temperature",["Maximum context length|It limits input size.","Number of tokens in the training set|This is not an inference setting.","Model parameter count|It is fixed by the model."],
 "Lower temperature makes outputs less random.")
S(M,"3.1","A company wants to try several foundation models from different providers through a single managed API. Which AWS service fits BEST?",
 "Amazon Bedrock",["Amazon SageMaker Ground Truth|It labels data.","AWS Glue|It prepares data.","Amazon Comprehend|It analyses text."],
 "Bedrock offers managed access to foundation models.")
S(M,"3.2","A team wants to adapt a foundation model to its own labelled examples to improve task performance. Which technique is this?",
 "Fine-tuning",["Prompt injection|It is an attack.","Data masking|It hides values.","Tokenisation of the output|It is a text step."],
 "Fine-tuning updates a model with domain data.")
S(R,"4.1","A hiring model rejects qualified candidates from one group more often. Which responsible AI concern is this?",
 "Bias and fairness",["Latency|It concerns speed.","Cost optimisation|It concerns spending.","Availability|It concerns uptime."],
 "Systematically different outcomes for groups indicate bias.")
S(R,"4.2","A bank needs to show a regulator why a model declined a loan. Which concept is MOST relevant?",
 "Explainability",["Elasticity|It concerns scaling.","Throughput|It concerns volume.","Tokenisation|It is a text step."],
 "Explainability describes why a model made a decision.")
S(V,"5.1","A company wants to keep customer prompts private and avoid using them to train the provider's models. Which practice is MOST appropriate?",
 "Use services and settings that guarantee data is not used for training",["Share the data publicly for transparency|It exposes customers.","Disable encryption to improve speed|It weakens protection.","Store prompts in a public bucket|It exposes them."],
 "Data privacy controls restrict how prompts are used.")
