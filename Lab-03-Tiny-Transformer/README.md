# Lab 03 - Developing a Tiny Transformer Language Model

## Laboratory Session

Lab 03 - Developing a Tiny Transformer Language Model

## Objective

The aim of this lab was to understand how a Transformer language model works and how it can be trained to generate short stories.

## Tasks and Implementation

I completed this practical using Python, PyTorch and Google Colab with a T4 GPU.

1. Loaded the TinyStories dataset from Hugging Face and explored three sample stories.
2. Selected 5,000 stories and performed character-level tokenization.
3. Split the data into 90% training and 10% validation data.
4. Built a Transformer using token embeddings, positional embeddings, masked multi-head self-attention, feed-forward layers and layer normalization.
5. Initialized the model and configured the AdamW optimizer and cross-entropy loss function.
6. Trained the model using next-token prediction.
7. Monitored training and validation loss and plotted the loss curves.
8. Evaluated the model using validation loss and perplexity.
9. Generated stories using the prompt "Once upon a time".
10. Tested different model settings by changing the number of layers, attention heads and training iterations.
11. Saved the trained model and its configuration for future use.

I also completed the optional task by creating a Gradio interface for story generation.

## Model Configuration

| Parameter | Value |
| --- | --- |
| Selected stories | 5,000 |
| Total characters | 4,186,738 |
| Vocabulary size | 90 |
| Batch size | 64 |
| Context window | 128 |
| Embedding size | 128 |
| Transformer layers | 4 |
| Attention heads | 4 |
| Dropout | 0.1 |
| Learning rate | 0.0003 |
| Maximum iteration index | 2500 |
| Optimizer | AdamW |

## Results and Evidence

Both training and validation loss decreased during training.

| Metric | Result |
| --- | --- |
| Training loss at step 2500 | 1.2625 |
| Validation loss at step 2500 | 1.2809 |
| Final validation loss | 1.2795 |
| Final validation perplexity | 3.59 |

### Model Experiments

| Model | Layers | Heads | Iterations | Validation Loss | Perplexity |
| --- | --- | --- | --- | --- | --- |
| Small | 2 | 2 | 1000 | 1.7685 | 5.86 |
| Main | 4 | 4 | 2500 | 1.2795 | 3.59 |
| Large | 6 | 8 | 2500 | 1.2371 | 3.45 |

The large model achieved the lowest validation loss and perplexity in these experiments.

### Supporting Evidence

- [Source Code](notebooks/)
- [Screenshots and Experimental Results](results/)

## Observations

I noticed that the training and validation loss gradually decreased as the model learned from the stories.

The larger model produced better results than the smaller model. However, the model settings and training iterations were changed together.

Some generated sentences contained grammar mistakes and unclear words. This showed that a small language model still has limitations when generating meaningful stories.

The Gradio interface made it easier to test different prompts, output lengths and temperature values.

### Mechanisms Used to Improve Performance

- Multi-head self-attention helps the model learn relationships between characters.
- Masked attention prevents the model from accessing future tokens.
- Positional embeddings help the model understand the order of characters.
- Residual connections and layer normalization help stabilize training.
- Dropout helps reduce overfitting.
- AdamW helps optimize the model parameters.
- Temperature controls the randomness of generated text.

## Learning Outcomes

From this lab, I learned how to:

- Prepare text data for language model training.
- Perform character-level tokenization.
- Build a small Transformer architecture.
- Train and evaluate a language model.
- Understand training loss and perplexity.
- Experiment with different model settings.
- Save a trained model.
- Create a simple Gradio interface for story generation.

