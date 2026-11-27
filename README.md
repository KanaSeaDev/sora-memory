# LifeOS + Skills Backup

Backup of Sora/LifeOS installation + OpenCode config + skills + user data.
Created for clean reinstall of drives C/D/E/F.

## Contents

- opencode/ -> restore to ~/.config/opencode/ (i.e. C:\Users\<you>\.config\opencode\)
- lifeos-user/ -> restore to ~/.config/LIFEOS/USER/ (i.e. C:\Users\<you>\.config\LIFEOS\USER\)

## Restore steps

1. Reinstall OpenCode + LifeOS (official installer) OR clone this repo.
2. Copy opencode/* into ~/.config/opencode/.
3. Copy lifeos-user/* into ~/.config/LIFEOS/USER/.
4. Recreate secrets (NOT in this repo):
   - ~/.config/opencode/.env (API keys, GH_TOKEN)
   - ~/.config/opencode/service.json (password)
   - ~/.config/LIFEOS/USER/CONFIG/CREDENTIALS/youtube.json
5. Reinstall dependencies:
   - In ~/.config/opencode/LIFEOS/PULSE/: un install
   - In each skill with package.json/
ode_modules excluded: 
pm install / un install
6. Verify with LifeOS Doctor.

## Excluded (regenerable / secret)

node_modules, .env, service.json, credentials/*.json, MEMORY/STATE, MEMORY/OBSERVABILITY, build artifacts, binaries.
