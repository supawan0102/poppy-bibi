POPPY BIBI - CLOUD BUILD (ไม่ต้องติดตั้ง Python บนคอมของคุณเพื่อสร้าง EXE)

สิ่งที่โปรแกรมทำ:
- เปิดเป็นหน้าต่าง GUI ไม่มีหน้าต่าง Command Prompt ตอนลูกค้าใช้งาน
- ลากไฟล์ PNG มาวางได้ (เมื่อใช้ตัว EXE ที่ build พร้อม tkinterdnd2)
- เลือกไฟล์ PNG ผ่านปุ่มได้
- ตั้งปลายทางเริ่มต้นจาก %LOCALAPPDATA%\FiveM\FiveM.app\plugins\reshade-shaders\Textures
- ลูกค้าแก้ไขปลายทางได้ หรือกดเลือกโฟลเดอร์อื่นได้
- สำรอง Layer.png เดิมก่อนแทนที่

วิธีสร้าง EXE และปล่อยลิงก์ดาวน์โหลดผ่าน GitHub:
1. สร้าง GitHub repository ใหม่ ชื่อ Poppy-Bibi (เลือก Public หากต้องการให้ลูกค้าดาวน์โหลดได้โดยไม่ต้องล็อกอิน)
2. อัปโหลดไฟล์และโฟลเดอร์ทั้งหมดในชุดนี้ โดยต้องคงโฟลเดอร์ .github/workflows/build-release.yml ไว้
3. เข้าแท็บ Actions ของ repository แล้วเปิดใช้งาน Actions หาก GitHub ขอให้ยืนยัน
4. เลือก workflow ชื่อ Build Poppy Bibi Windows EXE แล้วกด Run workflow
5. ใส่ release tag เช่น v1.0.0 แล้วกด Run workflow
6. รอ workflow ทำงานจนเป็นสีเขียว จากนั้นเข้าแท็บ Releases
7. เปิด Release ล่าสุด จะมีไฟล์ Poppy Bibi.exe ให้ดาวน์โหลด
8. คัดลอกลิงก์ Release แล้วส่งให้ลูกค้าได้เลย

ลูกค้าไม่ต้องติดตั้ง Python และไม่ต้องโหลด ZIP/ไฟล์ BAT เพิ่ม ดาวน์โหลดเฉพาะ Poppy Bibi.exe จาก Release

หมายเหตุ:
- ไฟล์ EXE ที่สร้างจาก PyInstaller อาจถูก Smart App Control/แอนติไวรัสเตือน เพราะยังไม่มีใบรับรอง code signing ที่ยืนยันผู้เผยแพร่ ไม่ควรแนะนำให้ลูกค้าปิดระบบป้องกัน Windows
- โปรแกรมจะติดตั้งได้เมื่อโฟลเดอร์ปลายทางมีอยู่จริงและผู้ใช้มีสิทธิ์เขียนไฟล์ หาก FiveM อยู่คนละตำแหน่ง ลูกค้าสามารถแก้ไขช่องปลายทางได้
- ก่อนแจกจริง ควรทดสอบ EXE บน Windows 10/11 และตรวจว่า FiveM ปิดอยู่ขณะติดตั้ง
