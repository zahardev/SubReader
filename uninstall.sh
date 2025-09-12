#!/bin/bash
# Uninstallation script for SubReader.
# This script removes the global 'subreader' command.

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${GREEN}Uninstalling SubReader...${NC}"

# Remove the subreader command
if [ -f "$HOME/bin/subreader" ]; then
    echo -e "${GREEN}Removing subreader command...${NC}"
    rm "$HOME/bin/subreader"
fi

# Remove the config symlink
if [ -L "$HOME/bin/subreader-config" ]; then
    echo -e "${GREEN}Removing config symlink...${NC}"
    rm "$HOME/bin/subreader-config"
fi

# Remove ~/bin from PATH if it's there (optional - user might want to keep it)
# Note: This is commented out because ~/bin might be used for other things
# echo -e "${YELLOW}Note: ~/bin directory was not removed as it might contain other commands.${NC}"

echo -e "${GREEN}Uninstallation complete!${NC}"
echo -e "${GREEN}SubReader has been removed from your system.${NC}"
