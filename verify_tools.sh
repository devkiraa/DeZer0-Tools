#!/bin/bash

# Flag to track if any errors are found
error_found=0

# Iterate over all directories in the root of the repository
for dir in */; do
    # Check if the directory contains a manifest.json file
    if [ -f "$dir/manifest.json" ]; then
        # Check if the manifest.json file is valid JSON
        if ! jq . "$dir/manifest.json" > /dev/null; then
            echo "Error: Invalid JSON in $dir/manifest.json"
            error_found=1
        fi

        # Get the id and script_filename from the manifest.json file
        id=$(jq -r .id "$dir/manifest.json")
        script_filename=$(jq -r .script_filename "$dir/manifest.json")

        # Check if the id matches the directory name
        if [ "$id" != "$(basename "$dir")" ]; then
            echo "Error: The id in $dir/manifest.json does not match the directory name"
            error_found=1
        fi

        # Check if the script_filename matches the python script name
        if [ "$script_filename" != "$id.py" ]; then
            echo "Error: The script_filename in $dir/manifest.json does not match the python script name"
            error_found=1
        fi

        # Check if the python script exists
        if [ ! -f "$dir/$script_filename" ]; then
            echo "Error: The python script $dir/$script_filename does not exist"
            error_found=1
        fi
    fi
done

# Check if any errors were found
if [ $error_found -eq 0 ]; then
    echo "All tools have been verified successfully."
fi
