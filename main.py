"""
The Historical Court - Multi-Agent System
ระบบจำลองศาลประวัติศาสตร์สำหรับวิเคราะห์บุคคลหรือเหตุการณ์ทางประวัติศาสตร์

โครงสร้าง:
1. The Inquiry - รับหัวข้อจากผู้ใช้
2. The Investigation - Admirer และ Critic ค้นหาข้อมูลแบบขนาน
3. The Trial & Review - Judge ตรวจสอบและให้ค้นหาเพิ่มถ้าจำเป็น (Loop)
4. The Verdict - สร้างรายงานสรุปและบันทึกเป็นไฟล์
"""

import os
from concurrent.futures import ThreadPoolExecutor, as_completed
from agents import AdmirerAgent, CriticAgent, JudgeAgent


class HistoricalCourt:
    """ระบบ Multi-Agent สำหรับวิเคราะห์ประวัติศาสตร์"""
    
    def __init__(self):
        # สร้าง agents
        self.admirer = AdmirerAgent()
        self.critic = CriticAgent()
        self.judge = JudgeAgent()
        
        # Session state
        self.state = {
            'topic': '',
            'pos_data': '',
            'neg_data': '',
            'verdict': ''
        }
        
        # สร้างโฟลเดอร์ outputs ถ้ายังไม่มี
        if not os.path.exists('outputs'):
            os.makedirs('outputs')
    
    def step1_inquiry(self):
        """Step 1: The Inquiry - รับหัวข้อจากผู้ใช้"""
        print("\n" + "=" * 70)
        print("THE HISTORICAL COURT".center(70))
        print("ระบบวิเคราะห์ประวัติศาสตร์แบบ Multi-Agent".center(70))
        print("=" * 70 + "\n")
        
        topic = input("กรุณาใส่หัวข้อประวัติศาสตร์ที่ต้องการวิเคราะห์: ").strip()
        
        if not topic:
            print("⚠️  กรุณาระบุหัวข้อ")
            return False
        
        self.state['topic'] = topic
        print(f"\n✓ รับหัวข้อ: {topic}")
        
        return True
    
    def step2_investigation(self, pos_keywords=None, neg_keywords=None):
        """
        Step 2: The Investigation - ค้นหาข้อมูลแบบขนาน (Parallel)
        
        Args:
            pos_keywords: keywords เพิ่มเติมสำหรับ Admirer
            neg_keywords: keywords เพิ่มเติมสำหรับ Critic
        """
        print("\n" + "=" * 70)
        print("[ STEP 2: THE INVESTIGATION - การสืบสวน ]".center(70))
        print("=" * 70)
        
        topic = self.state['topic']
        
        # ใช้ ThreadPoolExecutor สำหรับ Parallel Processing
        with ThreadPoolExecutor(max_workers=2) as executor:
            # Submit tasks
            future_pos = executor.submit(
                self.admirer.investigate, 
                topic, 
                pos_keywords
            )
            future_neg = executor.submit(
                self.critic.investigate, 
                topic, 
                neg_keywords
            )
            
            # รอผลลัพธ์
            results = {}
            for future in as_completed([future_pos, future_neg]):
                if future == future_pos:
                    results['pos'] = future.result()
                else:
                    results['neg'] = future.result()
        
        # บันทึกผลลัพธ์ลง state
        self.state['pos_data'] = results['pos']
        self.state['neg_data'] = results['neg']
        
        print("\n✓ การสืบสวนเสร็จสิ้น")
    
    def step3_trial_and_review(self, max_iterations=3):
        """
        Step 3: The Trial & Review - ตรวจสอบและวนซ้ำถ้าจำเป็น (Loop)
        
        Args:
            max_iterations: จำนวนรอบสูงสุดที่อนุญาต
        
        Returns:
            bool: สำเร็จหรือไม่
        """
        print("\n" + "=" * 70)
        print("[ STEP 3: THE TRIAL & REVIEW - การพิจารณา ]".center(70))
        print("=" * 70)
        
        iteration = 1
        
        while iteration <= max_iterations:
            # Judge ตรวจสอบข้อมูล
            review_result = self.judge.review(
                self.state['topic'],
                self.state['pos_data'],
                self.state['neg_data'],
                iteration
            )
            
            # ตรวจสอบว่าควรออกจาก Loop หรือไม่
            if not review_result['should_continue']:
                print(f"\n✓ การพิจารณาเสร็จสิ้นในรอบที่ {iteration}")
                return True
            
            # ถ้ายังไม่เพียงพอ ให้ค้นหาเพิ่ม
            print(f"\n⟳ รอบที่ {iteration}: {review_result['feedback']}")
            print("กำลังค้นหาข้อมูลเพิ่มเติม...\n")
            
            # ค้นหาใหม่ด้วย keywords เพิ่มเติม
            self.step2_investigation(
                pos_keywords=review_result['pos_keywords'],
                neg_keywords=review_result['neg_keywords']
            )
            
            iteration += 1
        
        # ถ้าถึง max_iterations แล้วยังไม่เสร็จ
        print(f"\n⚠️  ถึงจำนวนรอบสูงสุด ({max_iterations}) แล้ว")
        print("กำลังดำเนินการสรุปผลด้วยข้อมูลที่มี...")
        
        return True
    
    def step4_verdict(self):
        """Step 4: The Verdict - สร้างรายงานสรุปและบันทึกไฟล์"""
        print("\n" + "=" * 70)
        print("[ STEP 4: THE VERDICT - คำพิพากษา ]".center(70))
        print("=" * 70)
        
        # สร้างรายงานสรุป
        verdict = self.judge.create_verdict(
            self.state['topic'],
            self.state['pos_data'],
            self.state['neg_data']
        )
        
        self.state['verdict'] = verdict
        
        # บันทึกเป็นไฟล์
        filename = self._save_verdict_to_file(verdict)
        
        # แสดงรายงาน
        print("\n" + verdict)
        print(f"\n✓ บันทึกรายงานที่: {filename}")
        
        return filename
    
    def _save_verdict_to_file(self, verdict: str) -> str:
        """บันทึกรายงานเป็นไฟล์ .txt"""
        # สร้างชื่อไฟล์จากหัวข้อ
        topic_clean = self.state['topic'].replace(' ', '_').replace('/', '-')
        filename = f"outputs/{topic_clean}_verdict.txt"
        
        # บันทึกไฟล์
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(verdict)
        
        return filename
    
    def run(self):
        """รันระบบทั้งหมด"""
        try:
            # Step 1: รับหัวข้อ
            if not self.step1_inquiry():
                return
            
            # Step 2: สืบสวนข้อมูล (Parallel)
            self.step2_investigation()
            
            # Step 3: พิจารณาและตรวจสอบ (Loop)
            self.step3_trial_and_review(max_iterations=3)
            
            # Step 4: สรุปผล
            filename = self.step4_verdict()
            
            print("\n" + "=" * 70)
            print("✓ ระบบทำงานเสร็จสมบูรณ์".center(70))
            print("=" * 70 + "\n")
            
        except KeyboardInterrupt:
            print("\n\n⚠️  ผู้ใช้ยกเลิกการทำงาน")
        except Exception as e:
            print(f"\n❌ เกิดข้อผิดพลาด: {str(e)}")
            import traceback
            traceback.print_exc()


def main():
    """ฟังก์ชันหลัก"""
    print("\n🏛️  เริ่มต้นระบบ The Historical Court...\n")
    
    # สร้างและรันระบบ
    court = HistoricalCourt()
    court.run()


if __name__ == "__main__":
    main()