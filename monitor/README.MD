# ระบบตรวจสอบสถานะเซิร์ฟเวอร์ (Server Status Monitor)

ระบบสำหรับตรวจสอบสถานะการเชื่อมต่อของเซิร์ฟเวอร์แบบ Real-time

## สมาชิกผู้พัฒนา
- นายณรงค์ฤทธิ์ เมธาวรากุล (รหัสนักศึกษา 6814951004)

1. Clone repository นี้ไปยังเครื่องคอมพิวเตอร์ของคุณ
   ```bash
   git clone https://github.com/onlycarticue/chapter4-1004
   cd monitor
   ```
2. ตั้งค่าเซิร์ฟเวอร์ที่ต้องการทดสอบใน `config/servers.json`
3. รันคำสั่ง:
   ```bash
   docker compose up -d --build
   ```
4. เปิดเบราว์เซอร์ไปที่ `http://localhost:8080`
5. หยุดระบบด้วยคำสั่ง:
   ```bash
   docker compose down
   ```

## ผลการทดสอบการทำงาน
### ภาพแสดงสถานะระบบตอนปกติ (Online)
![Server Online]
![alt text](<Screenshot 2026-12-04 095933.png>)

### ภาพแสดงสถานะระบบตอนจำลองการล่ม (Offline)
![Server Offline]
![alt text](<Screenshot 2026-12-04 102612.png>)
