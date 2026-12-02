# Lessons Learned & Troubleshooting

1. **Enabling Hardware Virtualization (Intel VT-x) in HP BIOS:**
   - Docker Desktop failed to start WSL 2 until Intel Virtualization Technology was enabled in the HP BIOS (`F10` -> System Configuration -> Virtualization Technology -> Enabled).
2. **Windows Command Prompt vs. Bash Line Continuations:**
   - Multi-line `docker run` commands using `\\` fail with `invalid reference format` in Windows `cmd`. Running the command on a single line resolved it.
3. **API Endpoint vs. Website Root URL:**
   - Requesting `https://open-meteo.com` returned HTML (`<!doctype html>`) and triggered a `JSONDecodeError`. Pointing `requests.get()` to `https://open-meteo.com` returned the expected JSON payload.
4. **Restarting Stopped Docker Containers:**
   - After a system reboot, SQLAlchemy threw `psycopg.errors.ConnectionTimeout` on `localhost:5432`. Checking `docker ps -a` showed the `pg` container was exited; `docker start pg` restored database connectivity immediately.
