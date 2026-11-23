#!/bin/bash
# UserPromptSubmit: lo stdout viene aggiunto al contesto di Claude.
echo "Branch corrente: $(git branch --show-current)"
echo "Ultimi commit:"
git log --oneline -3
