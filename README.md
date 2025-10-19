WHY TREE-BASED MODELS BEAT DEEP LEARNING ON TABULAR DATA

Despite all the hype around billion-parameter deep learning models, tree-based methods like Random Forests and XGBoost consistently outperform neural networks on tabular data. This isn't a fluke - it's backed by comprehensive research testing 15 classification and 19 regression datasets.

THE SURPRISING TRUTH

When researchers benchmarked various models on medium-sized tabular datasets with numerical features, the results were striking:

- Tree-based models (RandomForest, XGBoost) achieved 85-95% normalized accuracy on classification tasks
- Neural networks (MLPs, ResNets, Transformers) lagged behind at 60-80% accuracy
- On regression tasks, trees achieved 90-95% R² scores while deep learning struggled below 80%
- Even with extensive hyperparameter tuning (100+ iterations), neural networks couldn't close the gap

This performance difference persists for three fundamental reasons rooted in how these models work.

REASON 1: NEURAL NETS ARE BIASED TO OVERLY SMOOTH SOLUTIONS

Neural networks rely on gradient descent, which requires smooth, differentiable functions. This creates a fundamental problem: tabular data often contains irregular, jagged patterns that can't be easily differentiated.

Tree-based models create sharp, precise decision boundaries that fit irregular patterns perfectly. Neural networks, by contrast, generate smooth, curved boundaries that miss important details. On the electricity dataset, Random Forests learned irregular date patterns with 85% accuracy, while MLPs' smooth boundaries only achieved 80%.

The research found it's "hard, albeit not impossible" to find hyperparameters that let neural networks successfully learn irregular patterns. Meanwhile, trees handle them naturally without tuning.

REASON 2: UNINFORMATIVE FEATURES HURT NEURAL NETWORKS MORE

When researchers added random, uninformative features to datasets, neural networks suffered sharp performance drops. ResNets were especially vulnerable, dropping from 90% to 60% accuracy. Tree-based models stayed resilient with minimal degradation.

Conversely, removing low-importance features reduced the performance gap between models, proving that trees' advantage comes from better handling of noisy, irrelevant data.

Why do trees win here? Decision trees use Information Gain and Entropy to select ONLY the most informative features at each split. Neural networks, however, mix all features through layers, diluting signal with noise. Feature selection is built into trees - neural nets must learn it.

REASON 3: ROTATION INVARIANCE - A HIDDEN WEAKNESS

Neural networks are rotation invariant - they learn shapes and patterns that remain valid when data is rotated. This is fantastic for images (a cat rotated is still a cat) but problematic for tabular data.

Tabular data has a natural basis where features have specific meanings and relationships. Rotating or mixing features destroys their semantic meaning. For example, mixing "age" and "income" creates meaningless combinations.

The research found that after rotation:
- ResNets maintained their performance (rotation invariant)
- Tree models lost performance (not rotation invariant)
- On ORIGINAL unrotated data, trees beat ResNets by 15-20%

As the authors note, "there is a natural basis which encodes best data-biases, and which cannot be recovered by models invariant to rotations which potentially mixes features with very different statistical properties."

PRACTICAL TAKEAWAYS

Use tree-based models when:
- Working with tabular data with clear feature semantics
- Data has irregular patterns or non-smooth relationships
- Your dataset contains many features, some potentially irrelevant
- You need fast training and easier hyperparameter tuning

Use neural networks when:
- Working with images, text, or audio (unstructured data)
- Features benefit from learned representations and mixing
- You have massive datasets where deep learning scales better

The core principle: Build a diverse toolkit. No single model dominates all domains. Understanding model biases and weaknesses helps you choose the right tool for your specific problem, solving challenges effectively and efficiently.

Don't fall for the hype that deep learning is always the answer. Sometimes, the "simpler" tree-based methods are exactly what you need.

Read more on AI Made Simple Substack-- https://www.artificialintelligencemadesimple.com/p/why-tree-based-models-beat-deep-learning?utm_source=publication-search

