# pytest-bdd Playwright with BrowserStack

[pytest-bdd](https://pytest-bdd.readthedocs.io/) + [Playwright for Python](https://playwright.dev/python/) sample that runs on [BrowserStack Automate](https://automate.browserstack.com/) using the BrowserStack Python SDK.

## Prerequisites

- A BrowserStack account (sign up for a free trial [here](https://www.browserstack.com/users/sign_up))
- Python 3.10 or later (tested on 3.11)

## Setup

1. Clone the repo:

   ```sh
   git clone https://github.com/browserstack/pytest-bdd-playwright-browserstack.git
   cd pytest-bdd-playwright-browserstack
   ```

2. Install dependencies, ideally in a virtual environment:

   ```sh
   python3 -m venv env
   source env/bin/activate
   pip install -r requirements.txt
   ```

3. Set your BrowserStack credentials as environment variables, or put them in `userName` and `accessKey` in `browserstack.yml`. You can find them on your [account settings](https://www.browserstack.com/accounts/settings) page.

   ```sh
   export BROWSERSTACK_USERNAME="YOUR_USERNAME"
   export BROWSERSTACK_ACCESS_KEY="YOUR_ACCESS_KEY"
   ```

## Run Sample Test

Runs the add-to-cart scenario on bstackdemo.com across the platforms listed in `browserstack.yml`:

```sh
browserstack-sdk pytest -s tests/test_sample.py
```

## Run Local Test

Runs a scenario against `bs-local.com:45454` through BrowserStack Local. The SDK starts and stops the Local tunnel for you because `browserstackLocal: true` is set in `browserstack.yml`:

```sh
browserstack-sdk pytest -s tests/test_local.py
```

## Notes

- Platforms, parallels and build name are set in `browserstack.yml`; the SDK applies them without code changes.
- View your test results on the [Automate dashboard](https://automate.browserstack.com/).
- Understand how many parallel sessions you need with the [Parallel Test Calculator](https://www.browserstack.com/automate/parallel-calculator?ref=github).
