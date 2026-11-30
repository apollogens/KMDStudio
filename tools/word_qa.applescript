on run argv
    set sourceFile to (POSIX file (item 1 of argv)) as alias
    set destinationFile to POSIX file (item 2 of argv)
    set expectedName to item 3 of argv
    with timeout of 30 seconds
        tell application id "com.microsoft.Word"
            open sourceFile read only true add to recent files false
            set openedDocument to active document
            if name of openedDocument is not expectedName then error "Word opened a different document"
            try
                save as openedDocument file name (destinationFile as text) file format format PDF add to recent files false
            on error messageText number errorNumber
                close openedDocument saving no
                error messageText number errorNumber
            end try
            close openedDocument saving no
            return version
        end tell
    end timeout
end run
