import json

# Load the intents.json
with open('convo_ai_chatbot/intents.json', 'r', encoding='utf-8') as f:
    intents = json.load(f)

# Find the machine_learning intent
ml_intent = None
for intent in intents:
    if intent['tag'] == 'machine_learning':
        ml_intent = intent
        break

if not ml_intent:
    print("machine_learning intent not found!")
    exit()

# Get patterns from the original intent
en_patterns = ml_intent['patterns']['en']
hi_patterns = ml_intent['patterns']['hi']
kn_patterns = ml_intent['patterns']['kn']

# Define categorization for patterns
# machine_learning_definition - for "what is ml", "explain ml", "ml definition"
definition_en = [
    "What is machine learning?", "Explain ML", "ML definition",
    "What is ml", "ml definition", "define machine learning",
    "machine learning definition", "explain machine learning"
]
definition_hi = [
    "मशीन लर्निंग क्या है?", "ML समझाइए",
    "machine learning की परिभाषा", "ML की परिभाषा"
]
definition_kn = [
    "ಮಶೀನ್ ಲರ್ನಿಂಗ್ ಎಂದರೇನು?", "ML ವಿವರಿಸಿ"
]

# machine_learning_types - for "types of ml", "supervised learning", etc.
types_en = [
    "Types of ML", "Supervised learning", "Unsupervised learning",
    "Reinforcement learning", "Semi-supervised learning",
    "types of machine learning", "machine learning types"
]
types_hi = [
    "ML के प्रकार", "सुपरवाइज्ड लर्निंग", "अनसुपरवाइज्ड लर्निंग",
    "रिइन्फोर्समेंट लर्निंग"
]
types_kn = [
    "ML ಪ್ರಕಾರಗಳು", "ಸೂಪರ್‌ವೈಸ್ಡ್ ಲರ್ನಿಂಗ್",
    "ಅನ್‌ಸೂಪರ್‌ವೈಸ್ಡ್ ಲರ್ನಿಂಗ್"
]

# machine_learning_algorithms - for specific algorithms
algorithms_en = [
    "ML algorithms", "Linear regression", "Logistic regression",
    "Decision tree", "Random forest", "SVM", "Support vector machine",
    "K-means clustering", "KNN algorithm", "Naive Bayes",
    "Gradient descent", "Bias variance tradeoff",
    "Overfitting underfitting", "Regularization", "Cross validation",
    "Feature engineering", "Feature selection", "Dimensionality reduction",
    "PCA", "ML model evaluation", "Accuracy precision recall F1",
    "Confusion matrix", "ROC curve AUC", "ML with Python",
    "Scikit-learn", "ML pipeline", "ML deployment",
    "Transfer learning", "Ensemble methods", "Bagging boosting",
    "XGBoost", "Neural network", "Deep learning basics"
]
algorithms_hi = [
    "ML algorithms", "लीनियर रिग्रेशन", "लॉजिस्टिक रिग्रेशन",
    "डिसिजन ट्री", "रैंडम फॉरेस्ट", "SVM क्या है",
    "K-means clustering", "KNN algorithm", "Naive Bayes classifier",
    "Gradient descent", "Bias variance tradeoff", "Overfitting", "Underfitting",
    "Regularization", "Cross validation", "Feature engineering"
]

# Build new intents
new_intents = []

# 1. machine_learning_definition
new_intents.append({
    "tag": "machine_learning_definition",
    "patterns": {
        "en": definition_en + [p for p in en_patterns if any(kw in p.lower() for kw in ['what is machine', 'explain ml', 'ml definition', 'machine learning definition', 'define machine', 'ml meaning'])],
        "hi": definition_hi + [p for p in hi_patterns if any(kw in p for kw in ['क्या है', 'समझाइए', 'परिभाषा'])],
        "kn": definition_kn + [p for p in kn_patterns if any(kw in p for kw in ['ಎಂದರೇನು', 'ವಿವರಿಸಿ'])]
    },
    "responses": {
        "en": [
            "Machine Learning is a subset of AI that enables systems to learn from data without explicit programming. It focuses on developing algorithms that can improve automatically through experience."
        ],
        "hi": [
            "मशीन लर्निंग AI का एक उपसमुच्चय है जो सिस्टम को स्पष्ट प्रोग्रामिंग के बिना डेटा से सीखने में सक्षम बनाता है।"
        ],
        "kn": [
            "ಮಶೀನ್ ಲರ್ನಿಂಗ್ AI ಉಪಗಣವಾಗಿದ್ದು ಸಿಸ್ಟಮ್‌ಗಳಿಗೆ ಸ್ಪಷ್ಟ ಪ್ರೋಗ್ರಾಮಿಂಗ್ ಇಲ್ಲದೆ ಡೇಟಾದಿಂದ ಕಲಿಯಲು ಅನುವು allows."
        ]
    }
})

# 2. machine_learning_types
new_intents.append({
    "tag": "machine_learning_types",
    "patterns": {
        "en": types_en + [p for p in en_patterns if any(kw in p.lower() for kw in ['type of', 'learning'])],
        "hi": types_hi + [p for p in hi_patterns if any(kw in p for kw in ['प्रकार', 'लर्निंग'])],
        "kn": types_kn + [p for p in kn_patterns if any(kw in p for kw in ['ಪ್ರಕಾರ', 'ಲರ್ನಿಂಗ್'])]
    },
    "responses": {
        "en": [
            "ML has three main types:\n1. Supervised Learning - learns from labeled data\n2. Unsupervised Learning - finds patterns in unlabeled data\n3. Reinforcement Learning - learns through rewards and penalties"
        ],
        "hi": [
            "ML के तीन मुख्य प्रकार हैं:\n1. सुपरवाइज्ड लर्निंग - लेबल्ड डेटा से सीखता है\n2. अनसुपरवाइज्ड लर्निंग - अनलेबल्ड डेटा में पैटर्न खोजता है\n3. रिइन्फोर्समेंट लर्निंग - पुरस्कार और दंड से सीखता है"
        ],
        "kn": [
            "ML ಮೂರು ಮುಖ್ಯ ಪ್ರಕಾರಗಳಾಗಿವೆ:\n1. ಸೂಪರ್‌ವೈಸ್ಡ್ ಲರ್ನಿಂಗ್ - ಲೇಬಲ್ ಡೇಟಾದಿಂದ ಕಲಿಯುತ್ತದೆ\n2. ಅನ್‌ಸೂಪರ್‌ವೈಸ್ಡ್ ಲರ್ನಿಂಗ್ - ಅನ್‌ಲೇಬಲ್ ಡೇಟಾದಲ್ಲಿ ಮಾದರಿಗಳನ್ನು ಕಂಡುಹುತ್ತದೆ\n3. ರಿಇನ್‌ಫೋರ್ಸ್‌ಮೆಂಟ್ ಲರ್ನಿಂಗ್ - ಪುರಸ್ಕಾರ ಮತ್ತು ದಂಡನೆಗಳಿಂದ ಕಲಿಯುತ್ತದೆ"
        ]
    }
})

# 3. machine_learning_algorithms
new_intents.append({
    "tag": "machine_learning_algorithms",
    "patterns": {
        "en": algorithms_en + [p for p in en_patterns if any(kw in p.lower() for kw in ['regression', 'tree', 'forest', 'svm', 'knn', 'k-means', 'naive', 'gradient', 'neural', 'xgb', 'ensemble', 'pca', 'feature', 'accuracy', 'confusion', 'roc', 'deployment', 'pipeline', 'bias', 'overfit', 'underfit', 'regularization', 'cross validation', 'ensemble', 'bagging', 'boosting'])],
        "hi": algorithms_hi + [p for p in hi_patterns if any(kw in p for kw in ['रिग्रेशन', 'ट्री', 'SVM', 'KNN', 'Naive', 'Gradient', 'Neural', 'XGBoost', 'PCA', 'Feature', 'Accuracy', 'Confusion', 'Regularization'])]
    },
    "responses": {
        "en": [
            "Common ML algorithms include:\n1. Linear/Logistic Regression - for prediction\n2. Decision Tree/Random Forest - for classification\n3. SVM - for margin-based classification\n4. KNN - instance-based learning\n5. K-Means - for clustering\n6. Naive Bayes - probabilistic classification"
        ],
        "hi": [
            "सामान्य ML एल्गोरिदम में शामिल हैं:\n1. लीनियर/लॉजिस्टिक रिग्रेशन - भविष्यवाणी के लिए\n2. डिसिजन ट्री/रैंडम फॉरेस्ट - वर्गीकरण के लिए\n3. SVM - मार्जिन-आधारित वर्गीकरण\n4. KNN - इंस्टेंस-आधारित लर्निंग\n5. K-Means - क्लस्टरिंग के लिए"
        ],
        "kn": [
            "ಸಾಮಾನ್ಯ ML ಅಲ್ಗಾರಿದಮ್‌ಗಳು ಒಳಗೊಂಡಿವೆ:\n1. ಲೀನಿಯರ್/ಲಾಜಿಸ್ಟಿಕ್ ರಿಗ್ರೆಶನ್ - ಮುನ್ಸಿನ ಊಹೆಗಾಗಿ\n2. ಡಿಸಿಷನ್ ಟ್ರೀ/ರ್ಯಾಂಡಮ್ ಫಾರೆಸ್ಟ್ - ವರ್ಗೀಕರಣಕ್ಕಾಗಿ\n3. SVM - ಮಾರ್ಜಿನ್-ಆಧಾರಿತ ವರ್ಗೀಕರಣ\n4. KNN - ಇನ್‌ಸ್ಟೆಂಸ್-ಆಧಾರಿತ ಕಲಿಕೆ\n5. K-Means - ಕ್ಲಸ್ಟರಿಂಗ್‌ಗಾಗಿ"
        ]
    }
})

# Remove the original machine_learning intent
intents = [i for i in intents if i['tag'] != 'machine_learning']

# Add the new intents
intents.extend(new_intents)

# Save updated intents
with open('convo_ai_chatbot/intents.json', 'w', encoding='utf-8') as f:
    json.dump(intents, f, ensure_ascii=False, indent=2)

print("Successfully split machine_learning into 3 intents!")
print(f"Total intents now: {len(intents)}")
