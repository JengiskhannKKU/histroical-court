"""
Agent Definitions สำหรับ The Historical Court System
ประกอบด้วย 3 Agents หลัก: Admirer, Critic, และ Judge
"""

from tools import WikipediaTool, ExitLoopTool


class AdmirerAgent:
    """
    Agent A: The Admirer
    บทบาท: ค้นหาและรวบรวมข้อมูลด้านบวก/ความสำเร็จของหัวข้อ
    """
    
    def __init__(self):
        self.wiki_tool = WikipediaTool()
        self.name = "The Admirer"
        self.role = "ผู้รวบรวมข้อมูลด้านบวก"
    
    def investigate(self, topic: str, additional_keywords: list = None) -> str:
        """
        สืบสวนและรวบรวมข้อมูลด้านบวก
        
        Args:
            topic: หัวข้อที่ต้องการสืบสวน
            additional_keywords: keywords เพิ่มเติมจาก Judge
        
        Returns:
            str: รายงานข้อมูลด้านบวก
        """
        # Keywords พื้นฐานสำหรับด้านบวก
        base_keywords = ['achievements', 'success', 'positive impact', 'contributions', 'legacy']
        
        # รวม keywords ที่ได้รับเพิ่มเติม
        if additional_keywords:
            keywords = list(set(base_keywords + additional_keywords))
        else:
            keywords = base_keywords
        
        print(f"\n[{self.name}] กำลังค้นหาข้อมูลด้านบวกเกี่ยวกับ '{topic}'...")
        print(f"[{self.name}] ใช้ keywords: {', '.join(keywords)}")
        
        # ค้นหาข้อมูล
        results = self.wiki_tool.search(topic, keywords)
        
        if not results['found']:
            return f"ไม่พบข้อมูลเกี่ยวกับ {topic} ใน Wikipedia"
        
        # สร้างรายงาน
        report = self._create_report(results, keywords)
        
        print(f"[{self.name}] รวบรวมข้อมูลเสร็จสิ้น")
        
        return report
    
    def _create_report(self, results: dict, keywords: list) -> str:
        """สร้างรายงานจากผลการค้นหา"""
        report_lines = []
        report_lines.append(f"=== รายงานด้านบวก: {results['title']} ===\n")
        
        # สรุปข้อมูลพื้นฐาน
        if results['summary']:
            report_lines.append("สรุปภาพรวม:")
            report_lines.append(results['summary'][:500] + "...\n")
        
        # ข้อมูลจาก sections ที่เกี่ยวข้อง
        if results['sections']:
            report_lines.append("ความสำเร็จและผลงานเด่น:")
            for section_title, content in results['sections'].items():
                report_lines.append(f"\n[{section_title}]")
                # แบ่งเป็นรายการ
                items = content.split('\n')
                for item in items:
                    if item.strip():
                        report_lines.append(f"{item}")
        
        return '\n'.join(report_lines)


class CriticAgent:
    """
    Agent B: The Critic
    บทบาท: ค้นหาและรวบรวมข้อมูลด้านลบ/ข้อถกเถียงของหัวข้อ
    """
    
    def __init__(self):
        self.wiki_tool = WikipediaTool()
        self.name = "The Critic"
        self.role = "ผู้รวบรวมข้อมูลด้านลบและข้อถกเถียง"
    
    def investigate(self, topic: str, additional_keywords: list = None) -> str:
        """
        สืบสวนและรวบรวมข้อมูลด้านลบ
        
        Args:
            topic: หัวข้อที่ต้องการสืบสวน
            additional_keywords: keywords เพิ่มเติมจาก Judge
        
        Returns:
            str: รายงานข้อมูลด้านลบ
        """
        # Keywords พื้นฐานสำหรับด้านลบ
        base_keywords = ['controversy', 'criticism', 'negative impact', 'failures', 'problems']
        
        # รวม keywords ที่ได้รับเพิ่มเติม
        if additional_keywords:
            keywords = list(set(base_keywords + additional_keywords))
        else:
            keywords = base_keywords
        
        print(f"\n[{self.name}] กำลังค้นหาข้อมูลด้านลบเกี่ยวกับ '{topic}'...")
        print(f"[{self.name}] ใช้ keywords: {', '.join(keywords)}")
        
        # ค้นหาข้อมูล
        results = self.wiki_tool.search(topic, keywords)
        
        if not results['found']:
            return f"ไม่พบข้อมูลเกี่ยวกับ {topic} ใน Wikipedia"
        
        # สร้างรายงาน
        report = self._create_report(results, keywords)
        
        print(f"[{self.name}] รวบรวมข้อมูลเสร็จสิ้น")
        
        return report
    
    def _create_report(self, results: dict, keywords: list) -> str:
        """สร้างรายงานจากผลการค้นหา"""
        report_lines = []
        report_lines.append(f"=== รายงานด้านลบ: {results['title']} ===\n")
        
        # ข้อมูลจาก sections ที่เกี่ยวข้อง
        if results['sections']:
            report_lines.append("ข้อถกเถียงและข้อวิพากษ์วิจารณ์:")
            for section_title, content in results['sections'].items():
                report_lines.append(f"\n[{section_title}]")
                # แบ่งเป็นรายการ
                items = content.split('\n')
                for item in items:
                    if item.strip():
                        report_lines.append(f"{item}")
        
        # ถ้าไม่มี sections ที่เฉพาะเจาะจง ให้ดึงจาก summary
        if not results['sections'] and results['summary']:
            report_lines.append("\nข้อมูลจากสรุปภาพรวม:")
            report_lines.append(results['summary'][:500] + "...")
        
        return '\n'.join(report_lines)


class JudgeAgent:
    """
    Agent C: The Judge
    บทบาท: ตรวจสอบความสมดุลของข้อมูล และสร้างรายงานสรุป
    """
    
    def __init__(self):
        self.exit_tool = ExitLoopTool()
        self.name = "The Judge"
        self.role = "ผู้พิพากษาและสรุปผล"
    
    def review(self, topic: str, pos_data: str, neg_data: str, iteration: int = 1) -> dict:
        """
        ตรวจสอบความสมบูรณ์และสมดุลของข้อมูล
        
        Args:
            topic: หัวข้อที่กำลังวิเคราะห์
            pos_data: ข้อมูลด้านบวก
            neg_data: ข้อมูลด้านลบ
            iteration: รอบการตรวจสอบ
        
        Returns:
            dict: {
                'should_continue': ควรค้นหาต่อหรือไม่,
                'feedback': ข้อเสนอแนะสำหรับการค้นหาครั้งต่อไป,
                'pos_keywords': keywords เพิ่มเติมสำหรับ Admirer,
                'neg_keywords': keywords เพิ่มเติมสำหรับ Critic
            }
        """
        print(f"\n[{self.name}] กำลังตรวจสอบข้อมูล (รอบที่ {iteration})...")
        
        # ตรวจสอบว่าควรออกจาก Loop หรือไม่
        exit_check = self.exit_tool.should_exit(pos_data, neg_data, min_points=3)
        
        print(f"[{self.name}] {exit_check['reason']}")
        
        if exit_check['should_exit']:
            print(f"[{self.name}] ข้อมูลครบถ้วนแล้ว กำลังสรุปผล...")
            return {
                'should_continue': False,
                'feedback': exit_check['reason'],
                'pos_keywords': [],
                'neg_keywords': []
            }
        else:
            # กำหนด keywords เพิ่มเติมตามข้อมูลที่ขาด
            pos_keywords, neg_keywords = self._suggest_keywords(
                topic, 
                exit_check['pos_count'], 
                exit_check['neg_count'],
                iteration
            )
            
            feedback = f"ต้องการข้อมูลเพิ่มเติม: {exit_check['reason']}"
            
            print(f"[{self.name}] แนะนำ keywords เพิ่มเติม:")
            if pos_keywords:
                print(f"  - สำหรับ Admirer: {', '.join(pos_keywords)}")
            if neg_keywords:
                print(f"  - สำหรับ Critic: {', '.join(neg_keywords)}")
            
            return {
                'should_continue': True,
                'feedback': feedback,
                'pos_keywords': pos_keywords,
                'neg_keywords': neg_keywords
            }
    
    def _suggest_keywords(self, topic: str, pos_count: int, neg_count: int, iteration: int) -> tuple:
        """แนะนำ keywords เพิ่มเติมตามข้อมูลที่ขาด"""
        pos_keywords = []
        neg_keywords = []
        
        # Keywords ชุดที่ 1 (iteration 1)
        pos_additional_1 = ['accomplishments', 'innovations', 'reforms']
        neg_additional_1 = ['scandals', 'conflicts', 'atrocities']
        
        # Keywords ชุดที่ 2 (iteration 2+)
        pos_additional_2 = ['influence', 'cultural impact', 'economic growth']
        neg_additional_2 = ['human rights', 'war crimes', 'oppression']
        
        if pos_count < 3:
            if iteration == 1:
                pos_keywords = pos_additional_1
            else:
                pos_keywords = pos_additional_2
        
        if neg_count < 3:
            if iteration == 1:
                neg_keywords = neg_additional_1
            else:
                neg_keywords = neg_additional_2
        
        return pos_keywords, neg_keywords
    
    def create_verdict(self, topic: str, pos_data: str, neg_data: str) -> str:
        """
        สร้างรายงานสรุปที่เป็นกลาง
        
        Args:
            topic: หัวข้อที่วิเคราะห์
            pos_data: ข้อมูลด้านบวก
            neg_data: ข้อมูลด้านลบ
        
        Returns:
            str: รายงานสรุปฉบับสุดท้าย
        """
        print(f"\n[{self.name}] กำลังสร้างรายงานสรุป...")
        
        verdict_lines = []
        verdict_lines.append("=" * 70)
        verdict_lines.append("THE HISTORICAL COURT VERDICT".center(70))
        verdict_lines.append("=" * 70)
        verdict_lines.append(f"\nหัวข้อ: {topic}")
        verdict_lines.append(f"วันที่: {self._get_current_date()}")
        verdict_lines.append("\n" + "=" * 70 + "\n")
        
        # ส่วนที่ 1: ด้านบวก
        verdict_lines.append("[ ด้านบวก - POSITIVE ASPECTS ]")
        verdict_lines.append("-" * 70)
        verdict_lines.append(pos_data)
        verdict_lines.append("\n" + "=" * 70 + "\n")
        
        # ส่วนที่ 2: ด้านลบ
        verdict_lines.append("[ ด้านลบ - NEGATIVE ASPECTS ]")
        verdict_lines.append("-" * 70)
        verdict_lines.append(neg_data)
        verdict_lines.append("\n" + "=" * 70 + "\n")
        
        # ส่วนที่ 3: สรุปที่เป็นกลาง
        verdict_lines.append("[ คำพิพากษา - BALANCED VERDICT ]")
        verdict_lines.append("-" * 70)
        verdict_lines.append(self._create_balanced_summary(topic, pos_data, neg_data))
        verdict_lines.append("\n" + "=" * 70)
        verdict_lines.append("\nจบการพิจารณา")
        verdict_lines.append("=" * 70)
        
        print(f"[{self.name}] สร้างรายงานสรุปเสร็จสิ้น")
        
        return '\n'.join(verdict_lines)
    
    def _create_balanced_summary(self, topic: str, pos_data: str, neg_data: str) -> str:
        """สร้างสรุปที่เป็นกลางจากข้อมูลทั้งสองฝั่ง"""
        summary_lines = []
        
        summary_lines.append(f"{topic} เป็นหัวข้อที่มีมิติหลากหลายและซับซ้อน")
        summary_lines.append("ซึ่งต้องพิจารณาจากหลายมุมมองเพื่อความเป็นธรรม\n")
        
        summary_lines.append("จากการตรวจสอบข้อมูลทางประวัติศาสตร์:")
        summary_lines.append("")
        summary_lines.append("1. มีผลงานและความสำเร็จที่สำคัญที่ไม่อาจปฏิเสธได้")
        summary_lines.append("   ซึ่งส่งผลกระทบต่อประวัติศาสตร์และสังคมโลก")
        summary_lines.append("")
        summary_lines.append("2. มีข้อถกเถียงและข้อวิพากษ์วิจารณ์ที่สำคัญ")
        summary_lines.append("   ซึ่งต้องนำมาพิจารณาควบคู่กันเพื่อความสมบูรณ์")
        summary_lines.append("")
        summary_lines.append("ดังนั้น การประเมินควรพิจารณาทั้งด้านบวกและด้านลบอย่างเป็นกลาง")
        summary_lines.append("โดยไม่ละเลยข้อเท็จจริงใดข้อเท็จจริงหนึ่ง เพื่อให้เกิดความเข้าใจ")
        summary_lines.append("ที่ครบถ้วนและยุติธรรมต่อประวัติศาสตร์")
        
        return '\n'.join(summary_lines)
    
    def _get_current_date(self) -> str:
        """ดึงวันที่ปัจจุบัน"""
        from datetime import datetime
        return datetime.now().strftime("%d/%m/%Y %H:%M:%S")