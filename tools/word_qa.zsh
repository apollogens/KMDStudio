#!/bin/zsh
# Render an independently checked local DOCX through Word for macOS for QA.
set -eu
if [[ $# -ne 2 || ! -f "$1" || "$1" != *.docx || -e "$2" ]]; then
  print -u2 "Usage: zsh tools/word_qa.zsh checked.docx new-output-directory"
  exit 2
fi
tool_dir=${0:A:h}
word_temp="$HOME/Library/Containers/com.microsoft.Word/Data/tmp"
staging=$(mktemp -d "$word_temp/kmdstudio-typography.XXXXXX")
staged_name="${staging:t}.docx"
trap 'rm -f "$staging/$staged_name" "$staging/word.pdf"; rmdir "$staging"' EXIT
cp "$1" "$staging/$staged_name"
chmod 400 "$staging/$staged_name"
osascript "$tool_dir/word_qa.applescript" "$staging/$staged_name" "$staging/word.pdf" "$staged_name"
cmp "$1" "$staging/$staged_name"
mkdir "$2"
cp "$staging/word.pdf" "$2/word.pdf"
swift "$tool_dir/word_qa_pages.swift" "$2/word.pdf" "$2/pages"
