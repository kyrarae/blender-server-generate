# Blender Server Generate

GitHub Action that mimics the Blender server-generate command to create a static extensions repository.

> **⚠️ Note:** Currently, the Python script responsible for generating the repository index does not have the same features as the internal Blender command. See [Features](#features) for more information.

## Description

The **Blender Server Generate** action generates a listing of all packages stored in a directory. This can be used to host packages which only require static-file hosting.

A Python script parses the internal `blender_manifest.toml` of each zip file to extract metadata such as versioning, tags, and permissions.

## Inputs

### `repo-dir`

**Description**: Path to the directory which contains the extensions.  
**Default**: `'./'` (current directory)

## Usage

```yaml
name: Example

on: push

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        uses: actions/checkout@v4

      - name: Generate Extensions Index
        uses: kyrarae/blender-server-generate@main
        with:
          repo-dir: './'
```

## Features

The following comparison outlines the core functionality of **Blender Server Generate** relative to the internal Blender command. While the action does not currently aim for full feature parity, the development roadmap may expand to include additional capabilities in the future.

| Function | Blender | GitHub action |
|:----|:---:|:---:|
| Generate a listing of all packages  | ☑ | ☑ |
| Optional server configuration (blocked extensions) | ☑ | ☒ |
| Create a HTML file for static hosting | ☑ | ☒ |
| Template for overriding HTML output | ☑ | ☒ |