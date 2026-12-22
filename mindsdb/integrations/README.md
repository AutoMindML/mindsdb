MindsDB integrations are broadly categorized into two types:

1. Datasources

Datasources in MindsDB refer to the different data storage and management systems that you can connect with MindsDB. These include traditional databases as well as data accessible through APIs. There are few different types of Datasources:

* [Databases](https://github.com/mindsdb/engine/blob/v25.12.0/docs/integrations/data-integrations/all-data-integrations.mdx)
* [Applications](https://github.com/mindsdb/engine/blob/v25.12.0/docs/integrations/app-integrations/binance.mdx)
* [Vector Databases](https://github.com/mindsdb/engine/blob/v25.12.0/docs/integrations/vector-db-integrations/chromadb.mdx)

2. AI-Engines

[AI-Engines](https://github.com/mindsdb/engine/blob/v25.12.0/docs/integrations/ai-overview.mdx) in MindsDB are the core of our AI and ML capabilities. This category encompasses a diverse range of artificial intelligence and machine learning modeling options, including:

  * Generative AI: Unlock the potential of generative algorithms for innovative solutions.
  * Automated Machine Learning (Auto-ML): Simplify complex ML processes with automation, making AI more accessible. 


## Directory Overview

* `/handlers`: Contains code for each integration, organized by handler names.
* `/utilities`: Utilities for tasks like parsing dates, filtering SQL, and managing dependencies.
* `/libs`: Libraries used across various handlers.

## How-to guides

The upstream documentation explains how to build a handler:

* [Building a Database Handler](https://github.com/mindsdb/engine/blob/v25.12.0/docs/contribute/data-handlers.mdx)
* [Building a Machine Learning Handler](https://github.com/mindsdb/engine/blob/v25.12.0/docs/contribute/ml-handlers.mdx)
* [Building an Application Handler](https://github.com/mindsdb/engine/blob/v25.12.0/docs/contribute/app-handlers.mdx)
