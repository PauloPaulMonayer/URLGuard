#!/bin/bash

echo "===================================="
echo "URLGuard - GitHub Upload Script"
echo "===================================="
echo ""

read -p "Enter your GitHub username: " username

echo ""
echo "Initializing Git..."
git init

echo ""
echo "Adding all files..."
git add .

echo ""
echo "Creating commit..."
git commit -m "🚀 Initial Release - URLGuard v1.0"

echo ""
echo "Setting up branch..."
git branch -M main

echo ""
echo "Connecting to GitHub..."
git remote add origin https://github.com/$username/URLGuard.git

echo ""
echo "Uploading to GitHub..."
git push -u origin main

echo ""
echo "===================================="
echo "Done! Your project is on GitHub!"
echo "Visit: https://github.com/$username/URLGuard"
echo "===================================="
