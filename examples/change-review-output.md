# Example: change review

Input: [terraform-plan.txt](terraform-plan.txt), a short fictional plan with two planted problems. This shows the report format the skill asks for. Your wording will differ.

> **Verdict: Not ready**
>
> **Blockers**
>
> 1. **The orders database will be destroyed.** `# forces replacement` on `identifier` means the current database is deleted and an empty one is created. `skip_final_snapshot = true` means no final snapshot is taken.
>    Fix: keep the old identifier, or plan a snapshot and restore with a tested recovery time.
> 2. **Administrator access may be lost.** The only SSH rule in this plan, port 22 from `10.0.0.0/8`, is being removed. If no other path exists, nobody can log in to undo the change.
>    Fix: confirm another access path works before applying.
>
> **Not shown in the plan:** deletion protection, existing backups, what connects to the database, and other access paths.
>
> **Go or no-go**
> - [ ] The plan no longer replaces `aws_db_instance.orders`
> - [ ] A restore from the latest backup has been tested
> - [ ] A second access path has been tested today
