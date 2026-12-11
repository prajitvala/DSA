
@echo off
title GitHub Auto Push

cd /d "D:\vala_Prajit\DSA"

echo Pulling latest GitHub changes...

git pull origin main --allow-unrelated-histories

if errorlevel 1 (
    echo Pull failed! Please resolve conflicts.
    pause
    exit /b 1
)

echo Pushing local files...

git add .
git commit -m "Update DSA files"

git push origin main

if errorlevel 1 (
    echo Push failed!
) else (
    echo Successfully pushed to GitHub!
)

pause

