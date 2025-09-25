@echo off
echo Starting Git push process...

echo Initializing Git repository...
git init

echo Adding all files...
git add .

echo Committing files...
git commit -m "AI Traffic Management System - Complete Implementation with Next.js frontend and Python backend"

echo Setting up remote...
git remote add origin https://github.com/kartick026/trafficprediction.git

echo Pushing to GitHub...
git branch -M main
git push -u origin main --force

echo Done!
pause
