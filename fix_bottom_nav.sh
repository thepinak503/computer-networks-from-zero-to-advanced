#!/bin/bash

# Fix bottom navigation markdown issues in all module READMEs
for dir in 00-introduction 01-network-types-and-architectures 02-network-models 03-physical-layer 04-data-link-layer 05-network-layer 06-routing 07-transport-layer 08-application-layer 09-network-security 10-wireless-and-mobile-networks 11-network-devices-and-infrastructure 12-network-performance 13-network-management-and-troubleshooting 14-virtualization-and-cloud-networking 15-modern-internet-architecture 16-advanced-networking 17-emerging-networking; do
  readme="$dir/README.md"
  if [ ! -f "$readme" ]; then
    continue
  fi
  
  # Fix missing bracket in Home link
  sed -i 's/| \*\*\[🏠 Home\](\.\.\/README\.md) \*\*/| **[🏠 Home](../README.md)**/g' "$readme"
  
  # Fix anchor format in Back to Top link - use a simpler anchor
  # The anchor should match the first heading
  sed -i 's/\[⬆ Back to Top\](#module-[0-9]*-[^)]*)/[⬆ Back to Top](#module-'$(echo $dir | cut -d- -f1)')/g' "$readme"
  
  echo "Fixed: $dir"
done

echo "Bottom nav fixes applied"
