
@echo off
title Push Files to GitHub

cd /d "D:\DSA"

echo ============================
echo       GITHUB AUTO PUSH
echo ============================

git init

git branch -M main

git remote get-url origin >nul 2>&1

if errorlevel 1 (
    git remote add origin https://github.com/prajitvala/DSA.git
) else (
    git remote set-url origin https://github.com/prajitvala/DSA.git
)

git add .

git commit -m "Update DSA files"

git push -u origin main

echo.
echo ============================
echo       PROCESS COMPLETED
echo ============================

pause
