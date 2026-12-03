# Clean Architecture Design

## Dependency Diagram

```mermaid
flowchart TD
    I["Infrastructure: CLI, SQLite, Composition Root"]
    A["Adapters: Memory Repository, Controllers, Presenters"]
    U["Application: Use Cases, DTOs, Repository Interface"]
    D["Domain: Entities and Business Rules"]

    I --> A
    A --> U
    U --> D
```

## Dependency Rule

Dependencies must point inward.
The domain and application layers must remain independent
of databases, frameworks, and user interfaces.

## Business Rules

- Budget alert threshold: 75%.
- Maximum amount per expense: 800 BOB.
- Expenses must have a positive amount.
- Expenses cannot have future dates.
- Only five predefined categories are allowed.
```
