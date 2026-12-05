# One orchestrator plus four standalone module skills

The repository ships one **Orchestrator Skill**, `product-ux-discovery`, that runs the four **Module Skills** in sequence, and each module can also be invoked on its own when its required input artifact already exists and passes inspection. A single giant skill was rejected because it would block entry from the middle of the process, and modules with no orchestrator were rejected because users could skip the psychology stage, which is the principle the whole system exists to protect.
