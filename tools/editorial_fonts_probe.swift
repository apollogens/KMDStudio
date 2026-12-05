import CoreText
import Foundation

let latin = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
let russian = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯабвгдеёжзийклмнопрстуфхцчшщъыьэюя"
let digits = "0123456789.,:/%"
let symbols = "₽€$£−±×÷≤≥→←↑↓≈°№–—«»‘’“”…"
let code = "#_{}[]<>=!&|^~+*-()" + String(UnicodeScalar(92)!) + "\"'@:"
let widthSamples = ["Ёлки, объём и точность измерений", "Readings, window and deadline", "0123456789"]
let fontSize: CGFloat = 1000

func metadata(for font: CTFont) -> [String: Any] {
    let characterSet = CTFontCopyCharacterSet(font) as CharacterSet
    let categories = ["latin": latin, "russian": russian, "digits": digits, "symbols": symbols, "code": code]
    let missing = categories.mapValues { String(String.UnicodeScalarView($0.unicodeScalars.filter { !characterSet.contains($0) })) }
    let widthPerEm = widthSamples.map { sample in
        let string = NSAttributedString(string: sample, attributes: [
            NSAttributedString.Key(kCTFontAttributeName as String): font
        ])
        let line = CTLineCreateWithAttributedString(string)
        return CTLineGetTypographicBounds(line, nil, nil, nil) / fontSize
    }
    let identifiers: [String: CFString] = [
        "family": kCTFontFamilyNameKey, "subfamily": kCTFontSubFamilyNameKey,
        "full": kCTFontFullNameKey, "postscript": kCTFontPostScriptNameKey,
        "copyright": kCTFontCopyrightNameKey, "version": kCTFontVersionNameKey
    ]
    var record: [String: Any] = identifiers.compactMapValues { CTFontCopyName(font, $0) as String? }
    record["missing"] = missing
    record["x_height_em"] = CTFontGetXHeight(font) / fontSize
    record["line_width_em"] = widthPerEm
    return record
}

func changeSession(filenames: [String], register: Bool) -> Int32 {
    var added: [URL] = []
    var succeeded = true
    for name in filenames {
        let url = URL(fileURLWithPath: name).resolvingSymlinksInPath()
        let inSession = CTFontManagerGetScopeForURL(url as CFURL) == .session
        if inSession == register { continue }
        var error: Unmanaged<CFError>?
        let ok = register
          ? CTFontManagerRegisterFontsForURL(url as CFURL, .session, &error)
          : CTFontManagerUnregisterFontsForURL(url as CFURL, .session, &error)
        if ok {
            if register { added.append(url) }
        } else {
            let details = error?.takeRetainedValue()
            let code = details.map(CFErrorGetCode) ?? 0
            fputs("Core Text session error \(code) for \(url.lastPathComponent)\n", stderr)
            succeeded = false
            if register {
                for newURL in added.reversed() {
                    var rollbackError: Unmanaged<CFError>?
                    if !CTFontManagerUnregisterFontsForURL(newURL as CFURL, .session, &rollbackError) {
                        let details = rollbackError?.takeRetainedValue()
                        let code = details.map(CFErrorGetCode) ?? 0
                        fputs("Core Text rollback error \(code) for \(newURL.lastPathComponent)\n", stderr)
                    }
                }
                break
            }
        }
    }
    return succeeded ? 0 : 1
}

let filenames = Array(CommandLine.arguments.dropFirst())
if let action = filenames.first, ["--session-register", "--session-unregister"].contains(action) {
    exit(changeSession(filenames: Array(filenames.dropFirst()), register: action == "--session-register"))
}
if filenames == ["--inventory"] {
    let inventory = Set(CTFontManagerCopyAvailableFontFamilyNames() as? [String] ?? [])
    let candidates = ["Manrope", "Onest", "Golos Text", "Unbounded", "Cormorant Garamond",
                      "Literata", "Alumni Sans", "JetBrains Mono", "IBM Plex Sans", "Inter",
                      "Geologica", "Bitter", "Lora", "Rubik", "Prata"]
    let result = Dictionary(uniqueKeysWithValues: candidates.map { ($0, inventory.contains($0)) })
    let data = try JSONSerialization.data(withJSONObject: result, options: [.prettyPrinted, .sortedKeys])
    print(String(decoding: data, as: UTF8.self))
    exit(0)
}

var records: [[String: Any]] = []
for filename in filenames {
    let url = URL(fileURLWithPath: filename)
    guard let descriptors = CTFontManagerCreateFontDescriptorsFromURL(url as CFURL) as? [CTFontDescriptor],
          descriptors.count == 1 else {
        fputs("Expected one usable face in \(url.lastPathComponent)\n", stderr)
        exit(1)
    }
    let font = CTFontCreateWithFontDescriptor(descriptors[0], fontSize, nil)
    guard let fontURL = CTFontCopyAttribute(font, kCTFontURLAttribute) as? URL,
          fontURL.resolvingSymlinksInPath() == url.resolvingSymlinksInPath() else {
        fputs("Core Text did not load \(url.lastPathComponent)\n", stderr)
        exit(1)
    }
    var record = metadata(for: font)
    record["filename"] = url.lastPathComponent
    records.append(record)
}
let data = try JSONSerialization.data(withJSONObject: records, options: [.prettyPrinted, .sortedKeys])
print(String(decoding: data, as: UTF8.self))
