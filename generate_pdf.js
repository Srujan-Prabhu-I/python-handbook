const { mdToPdf } = require('md-to-pdf');
const fs = require('fs');

(async () => {
    console.log("Starting PDF generation...");
    const start = Date.now();
    
    try {
        const pdf = await mdToPdf(
            { path: 'full_python_handbook.md' }, 
            { 
                dest: 'Python_Handbook.pdf',
                pdf_options: {
                    format: 'A4',
                    margin: { top: '18mm', right: '16mm', bottom: '20mm', left: '16mm' },
                    displayHeaderFooter: true,
                    headerTemplate: '<div style="display: none;"></div>',
                    footerTemplate: '<div style="width: 100%; text-align: center; font-size: 9px; color: #94a3b8; font-family: Inter, Helvetica, Arial, sans-serif;"><span class="pageNumber"></span></div>',
                    timeout: 0,
                    printBackground: true
                },
                launch_options: {
                    args: ['--no-sandbox', '--disable-setuid-sandbox'],
                    timeout: 0
                },
                stylesheet: ['style.css'],
                body_class: 'markdown-body',
            }
        );
        
        if (pdf) {
            fs.writeFileSync('Python_Handbook.pdf', pdf.content);
            const elapsed = ((Date.now() - start) / 1000).toFixed(1);
            const sizeMB = (pdf.content.length / (1024 * 1024)).toFixed(1);
            console.log(`PDF generated: Python_Handbook.pdf (${sizeMB} MB) in ${elapsed}s`);
        }
    } catch (e) {
        console.error("PDF generation failed:", e.message);
    }
})();
