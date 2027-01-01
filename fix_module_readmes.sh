#!/bin/bash

fix_module() {
  local dir=$1
  local title=$2
  local prev=$3
  local next=$4
  local readme="$dir/README.md"
  
  if [ ! -f "$readme" ]; then
    echo "Missing: $readme"
    return
  fi
  
  # Read the file
  local content=$(cat "$readme")
  
  # Check if already has the new navigation format
  if echo "$content" | grep -q "> \*\*Home\*\*: \[🏠 Repository Root\]"; then
    echo "Already updated: $dir"
    return
  fi
  
  # Extract everything after the first heading (first # line)
  local heading_line=$(echo "$content" | grep -n '^# Module' | head -1 | cut -d: -f1)
  if [ -z "$heading_line" ]; then
    heading_line=$(echo "$content" | grep -n '^# ' | head -1 | cut -d: -f1)
  fi
  
  if [ -z "$heading_line" ]; then
    echo "No heading found in $dir"
    return
  fi
  
  # Split into before and after heading
  local before=$(echo "$content" | head -n $heading_line)
  local after=$(echo "$content" | tail -n +$((heading_line + 1)))
  
  # Build nav block
  local nav_block=""
  nav_block+="\n---\n\n"
  nav_block+="> **Prerequisites**: See module details  \n"
  nav_block+="> **Estimated Time**: See module details  \n"
  
  if [ -z "$prev" ] || [ "$prev" = "none" ]; then
    nav_block+="> **Previous Module**: *None (Starting Module)*  \n"
  else
    local prev_title=$(echo "$prev" | sed 's/^[0-9]*-//' | sed 's/-/ /g')
    nav_block+="> **Previous Module**: [← Previous: $prev_title]($prev/README.md)  \n"
  fi
  
  if [ -z "$next" ] || [ "$next" = "none" ]; then
    nav_block+="> **Next Module**: *Final Module*  \n"
  else
    local next_title=$(echo "$next" | sed 's/^[0-9]*-//' | sed 's/-/ /g')
    nav_block+="> **Next Module**: [Next: $next_title →]($next/README.md)  \n"
  fi
  
  nav_block+="> **Home**: [🏠 Repository Root](../README.md)\n\n---\n"
  
  # Build bottom navigation and cross-references
  local bottom_nav=""
  bottom_nav+="\n---\n\n"
  bottom_nav+="## 🔗 Cross-References\n\n"
  bottom_nav+="This module connects to the following related concepts in other modules:\n\n"
  bottom_nav+="| Related Topic | Module | Connection |\n"
  bottom_nav+="|---------------|--------|------------|\n"
  bottom_nav+="| [See dependency graph](../ROADMAP.md#-dependency-graph) | All | Prerequisite and dependent modules |\n"
  bottom_nav+="\n---\n\n"
  bottom_nav+="<div align=\"center\">\n\n"
  # Create anchor from title
  local anchor=$(echo "$title" | tr '[:upper:]' '[:lower:]' | sed 's/[^a-z0-9]/-/g' | sed 's/--*/-/g' | sed 's/^-//' | sed 's/-$//')
  bottom_nav+="**[⬆ Back to Top](#module-${dir%%-*}-${anchor})** | **[🏠 Home](../README.md)"
  
  if [ -n "$prev" ] && [ "$prev" != "none" ]; then
    bottom_nav+=" | **[← Previous]($prev/README.md)"
  fi
  
  if [ -n "$next" ] && [ "$next" != "none" ]; then
    bottom_nav+=" | **[Next →]($next/README.md)"
  fi
  
  bottom_nav+="\n\n</div>\n"
  
  # Combine
  local new_content="$before$nav_block$after"
  # Remove any existing bottom navigation divs and add ours
  new_content=$(echo "$new_content" | sed '/<div align="center">/,/<\/div>/d')
  new_content=$(echo "$new_content" | sed '/## 🔗 Cross-References/,/^---$/d')
  new_content="${new_content}${bottom_nav}"
  
  echo "$new_content" > "$readme"
  echo "Updated: $dir"
}

# Fix all modules
fix_module "00-introduction" "Introduction to Computer Networks" "" "01-network-types-and-architectures"
fix_module "01-network-types-and-architectures" "Network Types & Architectures" "00-introduction" "02-network-models"
fix_module "02-network-models" "Network Models (OSI, TCP/IP)" "01-network-types-and-architectures" "03-physical-layer"
fix_module "03-physical-layer" "Physical Layer" "02-network-models" "04-data-link-layer"
fix_module "04-data-link-layer" "Data Link Layer" "03-physical-layer" "05-network-layer"
fix_module "05-network-layer" "Network Layer & IP" "04-data-link-layer" "06-routing"
fix_module "06-routing" "Routing" "05-network-layer" "07-transport-layer"
fix_module "07-transport-layer" "Transport Layer (TCP/UDP)" "06-routing" "08-application-layer"
fix_module "08-application-layer" "Application Layer" "07-transport-layer" "09-network-security"
fix_module "09-network-security" "Network Security" "08-application-layer" "10-wireless-and-mobile-networks"
fix_module "10-wireless-and-mobile-networks" "Wireless & Mobile Networks" "09-network-security" "11-network-devices-and-infrastructure"
fix_module "11-network-devices-and-infrastructure" "Network Devices & Infrastructure" "10-wireless-and-mobile-networks" "12-network-performance"
fix_module "12-network-performance" "Network Performance & Congestion" "11-network-devices-and-infrastructure" "13-network-management-and-troubleshooting"
fix_module "13-network-management-and-troubleshooting" "Network Management & Troubleshooting" "12-network-performance" "14-virtualization-and-cloud-networking"
fix_module "14-virtualization-and-cloud-networking" "Virtualization & Cloud Networking" "13-network-management-and-troubleshooting" "15-modern-internet-architecture"
fix_module "15-modern-internet-architecture" "Modern Internet Architecture" "14-virtualization-and-cloud-networking" "16-advanced-networking"
fix_module "16-advanced-networking" "Advanced Networking Concepts" "15-modern-internet-architecture" "17-emerging-networking"
fix_module "17-emerging-networking" "Emerging & Specialized Networking" "16-advanced-networking" ""

echo "All modules fixed!"
