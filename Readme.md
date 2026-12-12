# Claude Reviewer - Order Service CI

This project demonstrates a fictional order service protected by automated
GitHub workflows. It provides a small catalog of order statuses, verified
delivery estimates, customer-facing update formatting, unit tests, and
advisory pull-request review.

The delivery estimate comes only from the logistics snapshot. The service
does not calculate or invent delivery dates, and delivered or unknown orders
do not receive fabricated customer updates.

## Project flow

```mermaid
flowchart LR
    A[Pull request or push] --> B[GitHub Actions]
    B --> C[Unit tests]
    C -->|Failure| D[Block merge]
    C -->|Success| E{Push to main?}
    E -->|Yes| F[Release-readiness check]
    E -->|No| G[Pull-request review]
    G --> H[Claude advisory review]
    H --> I[Human developer decides]
```

## Components

- `src/order_status.py` - returns public status records for fictional orders.
- `src/logistics.py` - provides verified estimated delivery dates.
- `src/customer_update.py` - combines status text with verified delivery data.
- `tests/` - unit tests for public fields and delivery-estimate behavior.
- `.github/workflows/ci.yml` - runs unit tests and release-readiness checks.
- `.github/workflows/claude-review.yml` - adds an advisory Claude review to
  eligible pull requests.
- `examples/simulate_checks.py` - locally illustrates workflow decisions
  without calling GitHub or Claude.

## Run locally

From the repository root:

```bash
python3 -m unittest discover -s tests -v
```

The CI workflow runs the same unit-test command on pull requests and pushes to
`main`. The Claude review is advisory; it does not approve, merge, edit, or
deploy changes. 