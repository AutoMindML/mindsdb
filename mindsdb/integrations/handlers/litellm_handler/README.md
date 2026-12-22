## LiteLLM Handler

This documentation describes the integration of MindsDB with [LiteLLM](https://docs.litellm.ai/docs/), that allows you to call all LLM APIs using the OpenAI format.

## Prerequisites

Before proceeding, ensure the following prerequisites are met:

1. Install the server as the [root README](../../../../README.md#install) describes.
2. The lock file of that setup holds the packages for LiteLLM. They need no further step.


## Setup

Create an AI engine from the [LiteLLM handler](.).

```sql
CREATE ML_ENGINE litellm
FROM litellm;
```


## Usage

Here is how to create a model that answers questions:

```sql
CREATE MODEL chat_model
PREDICT text
USING
    engine="litellm",
    model="gpt-4",
    api_key="openai-api-key";
```

Query the model to get answer:

```sql
SELECT *
FROM mindsdb.chat_model
WHERE question = "How far is the moon?"
```

Here is the output:

```sql
+---------------------------+-------------------------------+
|question                   |answer                         |
+---------------------------+-------------------------------+
|How far is the moon?   |    384,400 km                     |
+---------------------------+-------------------------------+

```

<Tip>

**Next Steps**
Go to the [Use Cases](https://github.com/mindsdb/engine/blob/v25.12.0/docs/use-cases/overview.mdx) section to see more examples.
</Tip>

