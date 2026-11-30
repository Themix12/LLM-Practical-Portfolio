# Lab 04 - Fine-Tuning an LLM Using LoRA

## Laboratory Session

Lab 04 - Fine-Tuning an LLM using LoRA/QLoRA

## Objective

The aim of this lab was to learn how to fine-tune a pre-trained language model for a specific domain using LoRA. I selected a computer shop as the domain and compared the model responses before and after fine-tuning.

## Tasks and Implementation

I completed this lab using Python and Google Colab with a Tesla T4 GPU.

1. Installed and imported transformers, datasets, peft, trl, accelerate and bitsandbytes.
2. Checked GPU availability, GPU type and available memory.
3. Loaded the Qwen2.5-0.5B-Instruct model and tokenizer.
4. Created a dataset containing 30 question-and-answer pairs about NovaTech Computer Shop.
5. Configured LoRA using the PEFT library.
6. Fine-tuned the model using SFTTrainer.
7. Compared the original and fine-tuned models using three training questions.
8. Tested both models using three unseen questions.

## Model and Training Configuration

| Parameter | Value |
| --- | --- |
| Model | Qwen2.5-0.5B-Instruct |
| Fine-tuning method | LoRA |
| GPU | Tesla T4 |
| GPU memory | 14.56 GB |
| Dataset size | 30 Q&A pairs |
| LoRA rank | 8 |
| LoRA alpha | 16 |
| LoRA dropout | 0.05 |
| Target modules | q_proj, v_proj |
| Training epochs | 15 |
| Batch size | 2 |
| Gradient accumulation steps | 4 |
| Learning rate | 0.0002 |
| Maximum sequence length | 256 |

## Results and Evidence

The LoRA fine-tuning process was completed successfully. Both models were tested using the same six questions.

| Metric | Result |
| --- | --- |
| Training questions tested | 3 |
| Unseen questions tested | 3 |
| Total questions tested | 6 |
| Last logged training step | 60 |
| Last logged training loss | 0.393544 |

### Comparison of Model Responses

| Question | Original Model | Fine-Tuned Model |
| --- | --- | --- |
| What are your opening hours? | General AI response | Monday to Saturday, 9 AM to 5 PM |
| Do you offer delivery? | General AI response | International shipping |
| Do laptops have a warranty? | General warranty information | One-year warranty |
| Can I visit your shop on Sunday? | General AI response | Yes |
| How many days will my delivery take? | General delivery information | Depends on the distance |
| Can I pay using a credit card? | Alibaba Cloud payment information | Yes |

The fine-tuned model provided shorter and more domain-related answers, but some answers were still incorrect.

### Supporting Evidence

- [Python Source Code](notebooks/)
- [Practical Screenshots](screenshots/)

## Observations

I noticed that the original model mostly provided general answers because it did not know the specific details of the computer shop.

After fine-tuning, the model started answering questions in a style similar to a shop assistant.

However, some answers did not match the training dataset. For example, the model gave incorrect opening hours, delivery information and Sunday opening information.

The small training dataset may have limited the model's ability to learn the shop details accurately.

I also encountered a package dependency conflict during installation, but the required libraries were imported successfully and the training process was completed.

LoRA made it possible to fine-tune the model without updating all the original model parameters.

## Learning Outcomes

From this lab, I learned how to:

- Load a pre-trained instruction-tuned language model.
- Prepare a question-and-answer dataset.
- Configure LoRA using PEFT.
- Fine-tune a language model using SFTTrainer.
- Compare model responses before and after fine-tuning.
- Test a model using unseen questions.
- Identify incorrect answers and limitations of fine-tuned models.

