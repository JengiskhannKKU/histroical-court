"""
Tools สำหรับ Multi-Agent System
ประกอบด้วย Wikipedia Search Tool และ Exit Loop Tool

หมายเหตุ: ในเวอร์ชันนี้ใช้ข้อมูลจำลอง (Mock Data) เพื่อความสะดวกในการทดสอบ
ในการใช้งานจริง ควรเชื่อมต่อกับ Wikipedia API จริง
"""


class WikipediaTool:
    """Tool สำหรับค้นหาข้อมูลจาก Wikipedia (ใช้ Mock Data)"""
    
    def __init__(self):
        # Mock Wikipedia database สำหรับทดสอบ
        self.mock_database = self._create_mock_database()
    
    def _create_mock_database(self):
        """สร้างฐานข้อมูลจำลองสำหรับทดสอบ"""
        return {
            'genghis khan': {
                'title': 'Genghis Khan',
                'summary': 'Genghis Khan (c. 1162 – August 1227) was the founder and first Great Khan of the Mongol Empire, which became the largest contiguous empire in history after his death.',
                'achievements': [
                    'Founded the Mongol Empire, the largest contiguous land empire in history',
                    'United the nomadic tribes of Northeast Asia',
                    'Promoted trade and communication across Asia through the Silk Road',
                    'Implemented a written code of law called Yassa',
                    'Established a system of meritocracy in his empire',
                    'Promoted religious tolerance across the empire',
                    'Created an efficient postal system (Yam) for rapid communication'
                ],
                'controversies': [
                    'Responsible for the deaths of millions during his conquests',
                    'Destroyed numerous cities and civilizations including Khwarazm',
                    'Used psychological warfare and terror tactics extensively',
                    'Caused mass displacement of populations',
                    'Environmental damage from military campaigns',
                    'Destroyed irrigation systems in conquered territories',
                    'Systematic destruction of cultural heritage in conquered lands'
                ]
            },
            'napoleon bonaparte': {
                'title': 'Napoleon Bonaparte',
                'summary': 'Napoleon Bonaparte (1769-1821) was a French military and political leader who rose to prominence during the French Revolution.',
                'achievements': [
                    'Created the Napoleonic Code, which influenced legal systems worldwide',
                    'Established the Bank of France and stabilized French economy',
                    'Reformed education system with lycées and universities',
                    'Promoted merit-based advancement in military and government',
                    'Expanded French territory and influence across Europe',
                    'Supported religious tolerance through the Concordat of 1801',
                    'Improved infrastructure with roads and bridges'
                ],
                'controversies': [
                    'Led wars that resulted in millions of deaths across Europe',
                    'Reinstated slavery in French colonies in 1802',
                    'Crowned himself Emperor, ending republican ideals',
                    'Imposed heavy taxation on conquered territories',
                    'Suppressed freedom of press and political opposition',
                    'Failed invasion of Russia caused massive French casualties',
                    'Continental System caused economic hardship'
                ]
            },
            'world war ii': {
                'title': 'World War II',
                'summary': 'World War II (1939-1945) was a global war involving most of the world\'s nations, forming two opposing military alliances: the Allies and the Axis.',
                'achievements': [
                    'Led to the defeat of fascism in Europe and Asia',
                    'Resulted in the creation of the United Nations',
                    'Advanced medical technology and treatments',
                    'Accelerated decolonization movements',
                    'Promoted women\'s rights through wartime workforce participation',
                    'Technological innovations including radar and jet engines',
                    'Led to the Universal Declaration of Human Rights'
                ],
                'controversies': [
                    'Caused 70-85 million deaths, the deadliest conflict in history',
                    'Holocaust resulted in genocide of 6 million Jews',
                    'Atomic bombs killed hundreds of thousands in Japan',
                    'Widespread civilian casualties from bombing campaigns',
                    'Mass displacement of populations and refugees',
                    'War crimes committed by multiple nations',
                    'Long-term environmental and infrastructure damage'
                ]
            },
            'cold war': {
                'title': 'Cold War',
                'summary': 'The Cold War (1947-1991) was a period of geopolitical tension between the United States and the Soviet Union and their respective allies.',
                'achievements': [
                    'Avoided direct military conflict between superpowers',
                    'Space race led to significant technological advancement',
                    'Promoted spread of democracy in many regions',
                    'Led to arms control treaties like SALT and START',
                    'Encouraged economic development through Marshall Plan',
                    'Resulted in eventual fall of communist regimes in Eastern Europe',
                    'Promoted cultural exchanges and scientific cooperation'
                ],
                'controversies': [
                    'Proxy wars caused millions of deaths worldwide',
                    'Nuclear arms race threatened global annihilation',
                    'Supported dictatorships for strategic interests',
                    'CIA and KGB interference in sovereign nations',
                    'Vietnam War and Korean War caused massive casualties',
                    'Economic burden of military spending on both sides',
                    'Ideological division of families and communities'
                ]
            }
        }
    
    def search(self, query: str, keywords: list = None) -> dict:
        """
        ค้นหาข้อมูลจาก Wikipedia (Mock Data)
        
        Args:
            query: หัวข้อที่ต้องการค้นหา
            keywords: คำค้นเพิ่มเติม (เช่น ['achievements', 'success'])
        
        Returns:
            dict: {
                'title': ชื่อบทความ,
                'summary': สรุปเนื้อหา,
                'sections': ส่วนต่างๆ ที่เกี่ยวข้อง,
                'found': พบข้อมูลหรือไม่
            }
        """
        results = {
            'title': query,
            'summary': '',
            'sections': {},
            'found': False
        }
        
        # ค้นหาในฐานข้อมูลจำลอง (ไม่สนใจ case)
        query_lower = query.lower().strip()
        
        if query_lower in self.mock_database:
            data = self.mock_database[query_lower]
            results['found'] = True
            results['title'] = data['title']
            results['summary'] = data['summary']
            
            # กรองข้อมูลตาม keywords
            if keywords:
                is_positive = any(kw in ['achievements', 'success', 'positive', 'contributions', 'legacy', 
                                        'accomplishments', 'innovations', 'reforms', 'influence'] 
                                 for kw in keywords)
                is_negative = any(kw in ['controversy', 'criticism', 'negative', 'failures', 'problems',
                                        'scandals', 'conflicts', 'atrocities', 'human rights', 'war crimes'] 
                                 for kw in keywords)
                
                if is_positive and 'achievements' in data:
                    results['sections']['Achievements and Contributions'] = '\n'.join(
                        f"{i+1}. {item}" for i, item in enumerate(data['achievements'])
                    )
                
                if is_negative and 'controversies' in data:
                    results['sections']['Controversies and Criticism'] = '\n'.join(
                        f"{i+1}. {item}" for i, item in enumerate(data['controversies'])
                    )
            else:
                # ถ้าไม่มี keywords ให้เอาทั้งหมด
                if 'achievements' in data:
                    results['sections']['Achievements and Contributions'] = '\n'.join(
                        f"{i+1}. {item}" for i, item in enumerate(data['achievements'])
                    )
                if 'controversies' in data:
                    results['sections']['Controversies and Criticism'] = '\n'.join(
                        f"{i+1}. {item}" for i, item in enumerate(data['controversies'])
                    )
        else:
            # สำหรับหัวข้อที่ไม่มีในฐานข้อมูล
            results['summary'] = f"ไม่พบข้อมูลสำเร็จรูปสำหรับ '{query}' ในฐานข้อมูลจำลอง"
            results['sections']['Note'] = f"คุณสามารถเพิ่มข้อมูลสำหรับ '{query}' ใน mock_database หรือเชื่อมต่อกับ Wikipedia API จริง"
        
        return results


class ExitLoopTool:
    """Tool สำหรับออกจาก Loop เมื่อข้อมูลครบถ้วน"""
    
    @staticmethod
    def should_exit(pos_data: str, neg_data: str, min_points: int = 3) -> dict:
        """
        ตรวจสอบว่าควรออกจาก Loop หรือไม่
        
        Args:
            pos_data: ข้อมูลด้านบวก
            neg_data: ข้อมูลด้านลบ
            min_points: จำนวนประเด็นขั้นต่ำที่ต้องการ
        
        Returns:
            dict: {
                'should_exit': ควรออกจาก Loop หรือไม่,
                'reason': เหตุผล,
                'pos_count': จำนวนประเด็นด้านบวก,
                'neg_count': จำนวนประเด็นด้านลบ
            }
        """
        # นับจำนวนประเด็น (โดยประมาณจากจำนวนบรรทัดที่มีเนื้อหา)
        pos_lines = [line for line in pos_data.split('\n') if len(line.strip()) > 50]
        neg_lines = [line for line in neg_data.split('\n') if len(line.strip()) > 50]
        
        pos_count = len(pos_lines)
        neg_count = len(neg_lines)
        
        # ตรวจสอบเงื่อนไข
        if pos_count >= min_points and neg_count >= min_points:
            # ตรวจสอบความสมดุล (ไม่ควรแตกต่างกันมากกว่า 2 เท่า)
            ratio = max(pos_count, neg_count) / max(min(pos_count, neg_count), 1)
            if ratio <= 2.5:
                return {
                    'should_exit': True,
                    'reason': f'ข้อมูลครบถ้วนและสมดุล (Positive: {pos_count} points, Negative: {neg_count} points)',
                    'pos_count': pos_count,
                    'neg_count': neg_count
                }
            else:
                return {
                    'should_exit': False,
                    'reason': f'ข้อมูลไม่สมดุล (Positive: {pos_count} points, Negative: {neg_count} points)',
                    'pos_count': pos_count,
                    'neg_count': neg_count
                }
        else:
            return {
                'should_exit': False,
                'reason': f'ข้อมูลยังไม่เพียงพอ (Positive: {pos_count}/{min_points} points, Negative: {neg_count}/{min_points} points)',
                'pos_count': pos_count,
                'neg_count': neg_count
            }
    
    @staticmethod
    def exit(message: str = "Loop completed successfully") -> dict:
        """
        ออกจาก Loop
        
        Args:
            message: ข้อความสำหรับการออกจาก Loop
        
        Returns:
            dict: สถานะการออกจาก Loop
        """
        return {
            'exit': True,
            'message': message
        }