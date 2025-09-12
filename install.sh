#!/bin/bash
# Installation script for SubReader.
# This script makes SubReader globally available as 'subreader' command.

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${GREEN}Installing SubReader...${NC}"

# Get the directory where this script is located
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Check if ~/bin exists, if not create it
if [ ! -d "$HOME/bin" ]; then
    echo -e "${YELLOW}Creating ~/bin directory...${NC}"
    mkdir -p "$HOME/bin"
fi

# Add ~/bin to PATH if not already there
if [[ ":$PATH:" != *":$HOME/bin:"* ]]; then
    echo -e "${YELLOW}Adding ~/bin to PATH...${NC}"
    echo 'export PATH="$HOME/bin:$PATH"' >> ~/.bashrc
    echo -e "${YELLOW}Please run 'source ~/.bashrc' or restart your terminal to use the subreader command.${NC}"
fi

# Create a symlink to the subreader script in ~/bin
echo -e "${GREEN}Installing subreader command...${NC}"
if [ -L "$HOME/bin/subreader" ]; then
    rm "$HOME/bin/subreader"
fi
ln -s "$SCRIPT_DIR/subreader" "$HOME/bin/subreader"
chmod +x "$HOME/bin/subreader"

echo -e "${GREEN}Installation complete!${NC}"
echo -e "${GREEN}You can now run SubReader using: subreader${NC}"
echo ""
echo -e "${YELLOW}Note: If this is your first time installing, you may need to run:${NC}"
echo -e "${YELLOW}  source ~/.bashrc${NC}"
echo -e "${YELLOW}or restart your terminal for the command to be available.${NC}"
