import AppKit
import Foundation
import PDFKit

let arguments = CommandLine.arguments
guard arguments.count == 3,
      let document = PDFDocument(url: URL(fileURLWithPath: arguments[1])),
      (1...100).contains(document.pageCount) else {
    fatalError("Expected a Word diagnostic PDF with 1–100 pages and an output directory")
}
let output = URL(fileURLWithPath: arguments[2])
try FileManager.default.createDirectory(at: output, withIntermediateDirectories: false)
let scale = 1.6

for index in 0..<document.pageCount {
    guard let page = document.page(at: index) else { fatalError("Missing PDF page") }
    let bounds = page.bounds(for: .mediaBox)
    let width = Int(ceil(bounds.width * scale))
    let height = Int(ceil(bounds.height * scale))
    guard (1...3500).contains(width), (1...3500).contains(height),
          let colorSpace = CGColorSpace(name: CGColorSpace.sRGB),
          let context = CGContext(data: nil, width: width, height: height, bitsPerComponent: 8,
                                  bytesPerRow: width * 4, space: colorSpace,
                                  bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue) else {
        fatalError("Unsupported diagnostic page dimensions")
    }
    context.setFillColor(CGColor(red: 1, green: 1, blue: 1, alpha: 1))
    context.fill(CGRect(x: 0, y: 0, width: width, height: height))
    context.scaleBy(x: scale, y: scale)
    page.draw(with: .mediaBox, to: context)
    guard let image = context.makeImage(),
          let png = NSBitmapImageRep(cgImage: image).representation(using: .png, properties: [:]) else {
        fatalError("Could not prepare page PNG")
    }
    try png.write(to: output.appendingPathComponent(String(format: "page-%02d.png", index + 1)),
                  options: .withoutOverwriting)
}
print("\(document.pageCount) pages")
