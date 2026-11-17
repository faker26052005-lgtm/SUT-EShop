// High-fidelity Markdown to PDF Converter using PDFKit & DejaVu TrueType fonts
// Supports UTF-8 Vietnamese diacritics, tables, code blocks, headers and footers
const fs = require('fs');
const path = require('path');
const PDFDocument = require('pdfkit');

const fontRegular = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';
const fontBold = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';
const fontMono = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf';

function stripMarkdown(text) {
  return text
    .replace(/\*\*(.*?)\*\*/g, '$1')
    .replace(/\*(.*?)\*/g, '$1')
    .replace(/`([^`]+)`/g, '$1')
    .replace(/\[([^\]]+)\]\([^)]+\)/g, '$1')
    .replace(/\$+(.*?)\$+/g, '$1')
    .trim();
}

function convertMarkdownToPdf(inputPath, outputPath, docTitle) {
  if (!fs.existsSync(inputPath)) {
    console.warn(`[SKIP] File not found: ${inputPath}`);
    return;
  }

  console.log(`Converting: ${inputPath} -> ${outputPath}...`);
  const rawText = fs.readFileSync(inputPath, 'utf8');
  const lines = rawText.split('\n');

  const doc = new PDFDocument({
    size: 'A4',
    margin: 40,
    bufferPages: true,
    autoFirstPage: true
  });

  const writeStream = fs.createWriteStream(outputPath);
  doc.pipe(writeStream);

  const pageWidth = 595.28;
  const pageHeight = 841.89;
  const contentWidth = pageWidth - 80; // 515.28
  const maxY = pageHeight - 50;

  function ensureSpace(neededHeight) {
    if (doc.y + neededHeight > maxY) {
      doc.addPage();
    }
  }

  let inCodeBlock = false;
  let codeBuffer = [];
  let inTable = false;
  let tableRows = [];

  function flushTable() {
    if (tableRows.length === 0) return;
    
    // Parse table rows and compute max columns
    const parsedRows = tableRows.map(row => {
      const cells = row.split('|').map(c => stripMarkdown(c.trim()));
      // remove leading/trailing empty cells from splitting | cell | cell |
      if (cells.length > 0 && cells[0] === '') cells.shift();
      if (cells.length > 0 && cells[cells.length - 1] === '') cells.pop();
      return cells;
    }).filter(row => {
      // filter separator row like |:---|:---|
      return !row.every(c => /^:?-+:?$/.test(c.trim()));
    });

    if (parsedRows.length === 0) {
      tableRows = [];
      inTable = false;
      return;
    }

    const numCols = Math.max(...parsedRows.map(r => r.length));
    if (numCols === 0) {
      tableRows = [];
      inTable = false;
      return;
    }

    const colWidth = contentWidth / numCols;
    const rowHeight = 18;

    ensureSpace(parsedRows.length * rowHeight + 10);
    doc.moveDown(0.3);

    parsedRows.forEach((row, rIdx) => {
      ensureSpace(rowHeight);
      const y = doc.y;
      const isHeader = (rIdx === 0);

      // Background for header
      if (isHeader) {
        doc.rect(40, y, contentWidth, rowHeight).fillColor('#f6f8fa').fill();
      }

      // Draw cells
      for (let c = 0; c < numCols; c++) {
        const cellText = row[c] || '';
        const x = 40 + c * colWidth;

        // Border
        doc.rect(x, y, colWidth, rowHeight).strokeColor('#d0d7de').lineWidth(0.5).stroke();

        // Text
        doc.fillColor('#24292f');
        if (isHeader) {
          doc.font(fontBold).fontSize(7.5);
        } else {
          doc.font(fontRegular).fontSize(7.0);
        }

        doc.text(cellText, x + 3, y + 4, {
          width: colWidth - 6,
          height: rowHeight - 6,
          ellipsis: true
        });
      }

      doc.y = y + rowHeight;
    });

    doc.moveDown(0.4);
    tableRows = [];
    inTable = false;
  }

  function flushCodeBlock() {
    if (codeBuffer.length === 0) return;
    const codeText = codeBuffer.join('\n');
    doc.font(fontMono).fontSize(7.5);
    const textHeight = doc.heightOfString(codeText, { width: contentWidth - 16 });
    
    ensureSpace(Math.min(textHeight + 16, 200));
    const startY = doc.y;

    // Gray background
    doc.rect(40, startY, contentWidth, Math.min(textHeight + 12, maxY - startY))
       .fillColor('#f6f8fa').fill();
    doc.rect(40, startY, contentWidth, Math.min(textHeight + 12, maxY - startY))
       .strokeColor('#d0d7de').lineWidth(0.5).stroke();

    doc.fillColor('#1f2328').text(codeText, 48, startY + 6, {
      width: contentWidth - 16,
      lineGap: 1.5
    });

    doc.moveDown(0.5);
    codeBuffer = [];
    inCodeBlock = false;
  }

  for (let i = 0; i < lines.length; i++) {
    const line = lines[i];

    // Handle code blocks
    if (line.trim().startsWith('```')) {
      if (inTable) flushTable();
      if (inCodeBlock) {
        flushCodeBlock();
      } else {
        inCodeBlock = true;
        codeBuffer = [];
      }
      continue;
    }

    if (inCodeBlock) {
      codeBuffer.push(line);
      continue;
    }

    // Handle tables
    if (line.trim().startsWith('|') && line.trim().endsWith('|')) {
      inTable = true;
      tableRows.push(line.trim());
      continue;
    } else if (inTable) {
      flushTable();
    }

    // Empty lines
    if (line.trim().length === 0) {
      doc.moveDown(0.2);
      continue;
    }

    // Headings
    if (line.startsWith('# ')) {
      ensureSpace(40);
      doc.moveDown(0.6);
      doc.font(fontBold).fontSize(16).fillColor('#0969da').text(stripMarkdown(line.slice(2)));
      doc.moveDown(0.3);
      continue;
    }

    if (line.startsWith('## ')) {
      ensureSpace(32);
      doc.moveDown(0.5);
      doc.font(fontBold).fontSize(12.5).fillColor('#1f2328').text(stripMarkdown(line.slice(3)));
      const lineY = doc.y + 2;
      doc.strokeColor('#eaecef').lineWidth(1).moveTo(40, lineY).lineTo(pageWidth - 40, lineY).stroke();
      doc.moveDown(0.3);
      continue;
    }

    if (line.startsWith('### ')) {
      ensureSpace(26);
      doc.moveDown(0.4);
      doc.font(fontBold).fontSize(10.5).fillColor('#1f2328').text(stripMarkdown(line.slice(4)));
      doc.moveDown(0.2);
      continue;
    }

    if (line.startsWith('#### ')) {
      ensureSpace(20);
      doc.moveDown(0.3);
      doc.font(fontBold).fontSize(9.0).fillColor('#1f2328').text(stripMarkdown(line.slice(5)));
      doc.moveDown(0.2);
      continue;
    }

    // Horizontal Rule
    if (/^(\-{3,}|\*{3,}|_{3,})$/.test(line.trim())) {
      ensureSpace(15);
      doc.moveDown(0.3);
      const ruleY = doc.y;
      doc.strokeColor('#d0d7de').lineWidth(0.5).moveTo(40, ruleY).lineTo(pageWidth - 40, ruleY).stroke();
      doc.moveDown(0.3);
      continue;
    }

    // Blockquotes
    if (line.trim().startsWith('>')) {
      const quoteText = stripMarkdown(line.trim().replace(/^>+\s*/, ''));
      ensureSpace(20);
      const quoteY = doc.y;
      doc.strokeColor('#0969da').lineWidth(2.5).moveTo(40, quoteY).lineTo(40, quoteY + 14).stroke();
      doc.font(fontRegular).fontSize(8.5).fillColor('#57606a').text(quoteText, 48, quoteY + 2, {
        width: contentWidth - 10
      });
      doc.moveDown(0.2);
      continue;
    }

    // Bullet Lists
    if (/^\s*[-*+]\s+/.test(line)) {
      const indent = (line.match(/^\s*/)[0].length / 2) * 10;
      const bulletText = stripMarkdown(line.replace(/^\s*[-*+]\s+/, ''));
      ensureSpace(14);
      doc.font(fontRegular).fontSize(8.5).fillColor('#24292f');
      doc.text('• ' + bulletText, 40 + indent, doc.y, {
        width: contentWidth - indent,
        lineGap: 2
      });
      continue;
    }

    // Normal Paragraph Text
    ensureSpace(14);
    doc.font(fontRegular).fontSize(8.5).fillColor('#24292f');
    doc.text(stripMarkdown(line), 40, doc.y, {
      width: contentWidth,
      lineGap: 2.5
    });
  }

  // Flush remaining buffers if file ended inside block
  if (inTable) flushTable();
  if (inCodeBlock) flushCodeBlock();

  // Add Headers & Footers to all pages
  const range = doc.bufferedPageRange();
  for (let p = range.start; p < range.start + range.count; p++) {
    doc.switchToPage(p);

    // Header
    doc.font(fontRegular).fontSize(7.5).fillColor('#656d76');
    doc.text(`${docTitle} | MSSV: 23120138 – Nguyễn Quốc Kỳ`, 40, 20, {
      width: contentWidth,
      align: 'right'
    });
    doc.strokeColor('#eaecef').lineWidth(0.5).moveTo(40, 32).lineTo(pageWidth - 40, 32).stroke();

    // Footer
    doc.strokeColor('#eaecef').lineWidth(0.5).moveTo(40, pageHeight - 32).lineTo(pageWidth - 40, pageHeight - 32).stroke();
    doc.font(fontRegular).fontSize(7.5).fillColor('#656d76');
    doc.text(`Trang ${p + 1} / ${range.count}`, 40, pageHeight - 24, {
      width: contentWidth,
      align: 'center'
    });
  }

  doc.end();

  writeStream.on('finish', () => {
    const stats = fs.statSync(outputPath);
    console.log(`  ✓ Created: ${outputPath} (${Math.round(stats.size / 1024)} KB) [${range.count} pages]\n`);
  });
}

const docs = [
  {
    input: 'docs/main-report.md',
    output: 'docs/main-report.pdf',
    title: 'HW05 - Báo Cáo Kiểm Thử Hiệu Năng REST API (SUT EShop)'
  },
  {
    input: 'docs/ai-audit-report.md',
    output: 'docs/ai-audit-report.pdf',
    title: 'HW05 - Báo Cáo Kiểm Toán Tương Tác AI (AI Audit Report)'
  },
  {
    input: 'docs/ai-critique.md',
    output: 'docs/ai-critique.pdf',
    title: 'HW05 - Phê Bình Sử Dụng AI (AI Critique)'
  },
  {
    input: 'docs/bug-report.md',
    output: 'docs/bug-report.pdf',
    title: 'HW05 - Báo Cáo Lỗi & Điểm Nghẽn Hiệu Năng SUT EShop'
  },
  {
    input: 'docs/continuous-performance-testing-proposal.md',
    output: 'docs/continuous-performance-testing-proposal.pdf',
    title: 'HW05 - Đề Xuất Continuous Performance Testing CI/CD'
  }
];

docs.forEach(d => convertMarkdownToPdf(d.input, d.output, d.title));
