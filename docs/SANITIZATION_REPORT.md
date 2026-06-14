# Sanitization Report

## Removed from Public GitHub Version

The following file types were excluded from the final public repository:

- Windows executable files (`.exe`)
- Debug symbol files (`.pdb`)
- Visual Studio host executable files
- config/manifest files from compiled output
- original RAR archive
- private/university visual identity resources
- local build path metadata

## Why They Were Removed

The original compiled binary may contain hidden resources such as logos, local build paths, or private project metadata. Since the user requested that university identity should not appear publicly, these binary artifacts were excluded.

## What Was Kept

- Clean source-code implementation
- Documentation
- Portfolio screenshots
- Demo input and output images
- Author information for Hassan Abdulsalam Mohammed

## Author Allowed

The user's name is intentionally kept in the public version:

**Hassan Abdulsalam Mohammed**
