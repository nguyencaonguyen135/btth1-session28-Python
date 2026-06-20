import os
from abc import ABC, abstractmethod

class BaseEmployee(ABC):
    """
    Abstract Base Class acting as a template for all employees at Rikkei Education.
    Cannot be instantiated directly (Edge Case 1).
    """
    company_name = "Rikkei Education"
    base_salary_rate = 3000000  # Default base salary per unit

    def __init__(self, emp_code: str, name: str):
        # Validate employee code via static method upon creation
        if not self.validate_employee_code(emp_code):
            raise ValueError("Invalid employee code format.")
            
        self.emp_code = emp_code
        # Normalize name via direct assignment (or property setter if implemented)
        self.name = " ".join(name.strip().upper().split())
        self.__working_hours = 0.0  # Private attribute encapsulation

    @property
    def working_hours(self) -> float:
        """Property getter to read working hours. No setter to prevent tampering."""
        return self.__working_hours

    def add_working_hours(self, hours: float):
        """Internal safe method to increment working hours with validation."""
        if hours <= 0:
            raise ValueError("Working hours to add must be greater than 0.")
        self.__working_hours += hours

    @abstractmethod
    def calculate_salary(self) -> float:
        """Abstract method to calculate monthly salary based on specific roles."""
        pass

    @abstractmethod
    def update_kpi(self, progress: float):
        """Abstract method to update operational KPI metrics."""
        pass

    # --- OPERATOR OVERLOADING ---
    def __add__(self, other):
        """Overloads the '+' operator to sum working hours of two employees."""
        if not isinstance(other, BaseEmployee):
            return NotImplemented  # Edge Case 3: Handles invalid types gracefully
        return self.working_hours + other.working_hours

    def __lt__(self, other):
        """Overloads the '<' operator to compare working hours of two employees."""
        if not isinstance(other, BaseEmployee):
            return NotImplemented  # Edge Case 3: Handles invalid types gracefully
        return self.working_hours < other.working_hours

    # --- CLASS & STATIC METHODS ---
    @staticmethod
    def validate_employee_code(emp_code: str) -> bool:
        """
        Validates if employee code starts with 'RKE' and is exactly 10 characters.
        """
        return isinstance(emp_code, str) and emp_code.startswith("RKE") and len(emp_code) == 10

    @classmethod
    def update_base_salary_rate(cls, new_rate: float):
        """
        Updates the class-level base salary rate for the entire organization.
        """
        if new_rate <= 0:
            raise ValueError("Base salary rate must be greater than 0.")
        cls.base_salary_rate = new_rate


class Lecturer(BaseEmployee):
    """Subclass managing standard academic lecturers."""
    def __init__(self, emp_code: str, name: str):
        super().__init__(emp_code, name)
        self.teaching_slots = 0

    def conduct_class(self):
        """Increments teaching slots and automatically adds 2 working hours."""
        self.teaching_slots += 1
        self.add_working_hours(2.0)

    def calculate_salary(self) -> float:
        """Formula: (Hours * Base Rate) + (Slots * 500,000)"""
        return (self.working_hours * self.base_salary_rate) + (self.teaching_slots * 500000)

    def update_kpi(self, progress: float):
        """Lecturer KPI progress represents curriculum or student rating feedback."""
        if progress <= 0:
            raise ValueError("Performance data cannot be less than or equal to 0.") # Edge Case 2
        print(f"[KPI Update] Lecturer {self.name} updated curriculum completion to {progress}%.")


class AdmissionStaff(BaseEmployee):
    """Subclass managing standard student admission consultants."""
    def __init__(self, emp_code: str, name: str, kpi_target: float = 100000000.0):
        super().__init__(emp_code, name)
        self.revenue_generated = 0.0
        self.kpi_target = kpi_target

    def calculate_salary(self) -> float:
        """Formula: (Hours * Base Rate) + (5% Revenue Commission)"""
        return (self.working_hours * self.base_salary_rate) + (self.revenue_generated * 0.05)

    def update_kpi(self, progress: float):
        """Admission KPI progress represents newly closed deal/contract revenue."""
        if progress <= 0:
            raise ValueError("Performance data cannot be less than or equal to 0.") # Edge Case 2
        self.revenue_generated += progress


class HybridManager(Lecturer, AdmissionStaff):
    """
    Multiple Inheritance subclass combining roles of Lecturer and Admission Staff.
    MRO Order: HybridManager -> Lecturer -> AdmissionStaff -> BaseEmployee
    """
    def __init__(self, emp_code: str, name: str):
        # Cooperative multiple inheritance initialization
        super().__init__(emp_code, name)
        AdmissionStaff.__init__(self, emp_code, name)

    def calculate_salary(self) -> float:
        """Integrates components from both Lecturer and AdmissionStaff branches."""
        base_hourly_pay = self.working_hours * self.base_salary_rate
        lecturer_bonus = self.teaching_slots * 500000
        admission_commission = self.revenue_generated * 0.05
        return base_hourly_pay + lecturer_bonus + admission_commission

    def update_kpi(self, progress: float):
        """Defaults to routing revenue updates to the Admission component."""
        AdmissionStaff.update_kpi(self, progress)


class VietcombankCorporateService:
    def transfer_salary(self, employee: BaseEmployee, amount: float):
        print(f"[Hệ thống VCB Corporate]: Đang kết nối tới cổng chi trả Rikkei...")
        print(f"Xác thực đối tác bằng Duck Typing thành công!")
        print(f"Ngân hàng đối tác đã giải ngân thành công số tiền: {amount:,.0f} VND tới nhân sự {employee.emp_code}.")

class TechcombankCorporateService:
    def transfer_salary(self, employee: BaseEmployee, amount: float):
        print(f"[Hệ thống TCB Business API]: Đang thiết lập kênh truyền dữ liệu bảo mật...")
        print(f"Xác thực đối tác bằng Duck Typing thành công!")
        print(f"Ngân hàng Techcombank hoàn tất chuyển khoản: {amount:,.0f} VND tới tài khoản {employee.name}.")

def execute_payroll(payment_service, employee: BaseEmployee, amount: float):
    """
    Global standalone function validating Duck Typing.
    Raises AttributeError if the service interface lacks 'transfer_salary' (Edge Case 4).
    """
    if not hasattr(payment_service, "transfer_salary") or not callable(getattr(payment_service, "transfer_salary")):
        raise AttributeError("Cổng dịch vụ ngân hàng doanh nghiệp không hợp lệ hoặc chưa được liên kết liên thông kỹ thuật.")
    payment_service.transfer_salary(employee, amount)


def main():
    employees = []
    current_employee = None

    # Seeding some initial demo data for easier evaluation
    try:
        demo_lecturer = Lecturer("RKE0099999", "Nguyen Van An")
        demo_lecturer.add_working_hours(180)
        employees.append(demo_lecturer)
    except Exception:
        pass

    while True:
        print("\n===== RIKKEI EDUCATION HR SIMULATOR PRO =====")
        print("1. Tuyển dụng nhân sự mới (Chọn loại hợp đồng nhân sự)")
        print("2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)")
        print("3. Ghi nhận công nhật & Cập nhật KPI (Tính đa hình)")
        print("4. Tổng hợp quỹ lương và ngân sách chi trả")
        print("5. Kiểm tra gộp giờ làm việc & So sánh hiệu suất (Overloading)")
        print("6. Giải ngân lương qua Cổng thanh toán đối tác (Duck Typing)")
        print("7. Thoát chương trình")
        print("==============================================")
        
        if current_employee:
            print(f"-> [Nhân sự Đang Active: {current_employee.name} ({current_employee.emp_code})]")
        else:
            print("-> [Chưa có nhân sự nào active trong phiên làm việc]")

        choice = input("Chọn chức năng (1-7): ").strip()

        if choice == "1":
            print("\n--- CHỌN LOẠI NHÂN SỰ KHỞI TẠO ---")
            print("1. Lecturer (Giảng viên chuyên trách)")
            print("2. Admission Staff (Nhân viên Tuyển sinh)")
            print("3. Hybrid Manager (Quản lý kiêm Giảng dạy)")
            
            type_choice = input("Chọn loại nhân sự (1-3): ").strip()
            emp_code = input("Nhập mã nhân sự 10 ký tự: ").strip()
            
            if not BaseEmployee.validate_employee_code(emp_code):
                print("Mã nhân sự không hợp lệ! Phải gồm đúng 10 ký tự và bắt đầu bằng RKE.")
                continue
                
            name = input("Nhập họ và tên: ")
            
            try:
                if type_choice == "1":
                    emp = Lecturer(emp_code, name)
                    print("Tuyển dụng Giảng viên thành công!")
                elif type_choice == "2":
                    emp = AdmissionStaff(emp_code, name)
                    print("Tuyển dụng Nhân viên Tuyển sinh thành công!")
                elif type_choice == "3":
                    emp = HybridManager(emp_code, name)
                    print("Tuyển dụng Hybrid Manager thành công!")
                else:
                    print("Lựa chọn loại nhân sự không hợp lệ.")
                    continue
                
                employees.append(emp)
                current_employee = emp
                print(f"Tên nhân sự: {current_employee.name}")
                
            except Exception as e:
                print(f"Lỗi khởi tạo: {e}")

        elif choice == "2":
            if not current_employee:
                print("Lỗi: Vui lòng tuyển dụng hoặc kích hoạt một nhân sự trước.")
                continue
                
            print("\n--- THÔNG TIN NHÂN SỰ HIỆN TẠI ---")
            print(f"Loại nhân sự: {type(current_employee).__name__}")
            print(f"Tổ chức: {current_employee.company_name}")
            print(f"Mã nhân sự: {current_employee.emp_code}")
            print(f"Họ và tên: {current_employee.name}")
            print(f"Số giờ làm việc: {current_employee.working_hours} giờ")
            
            if isinstance(current_employee, Lecturer):
                print(f"Số ca đã dạy: {current_employee.teaching_slots} ca")
            if isinstance(current_employee, AdmissionStaff):
                print(f"Doanh số mang về: {current_employee.revenue_generated:,.0f} VND")
                
            print(f"Thứ tự kế thừa MRO: {[cls.__name__ for cls in type(current_employee).__mro__]}")

        elif choice == "3":
            if not current_employee:
                print("Lỗi: Chưa có nhân sự active.")
                continue
                
            print("\n--- GHI NHẬN CÔNG NHẬT & HIỆU SUẤT ---")
            print("1. Ghi nhận tham gia đứng lớp (Chỉ dành cho Giảng viên/Hybrid)")
            print("2. Cập nhật tiến độ KPI / Doanh số")
            task = input("Chọn tác vụ (1-2): ").strip()
            
            try:
                if task == "1":
                    if isinstance(current_employee, Lecturer):
                        current_employee.conduct_class()
                        print("Ghi nhận thành công! Thầy/Cô đã hoàn thành thêm 1 ca dạy.")
                        print(f"Số ca dạy hiện tại: {current_employee.teaching_slots} ca.")
                        print(f"Số giờ làm việc tích lũy: {current_employee.working_hours} giờ.")
                    else:
                        print("Lỗi: Nhân sự hiện tại không có chức năng giảng dạy.")
                elif task == "2":
                    val = float(input("Nhập giá trị hiệu suất / doanh số hợp đồng mới: "))
                    current_employee.update_kpi(val)
                    print("\nCập nhật KPI thành công!")
                    if isinstance(current_employee, AdmissionStaff):
                        print(f"Doanh số tích lũy mới: {current_employee.revenue_generated:,.0f} VND.")
            except ValueError as ve:
                print(f"[BẪY DỮ LIỆU]: Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0 ({ve})")
            except Exception as e:
                print(f"Lỗi: {e}")

        elif choice == "4":
            if not current_employee:
                print("Lỗi: Chưa có nhân sự active.")
                continue
                
            print("\n--- CHI TIẾT QUỸ LƯƠNG NHÂN SỰ ---")
            salary = current_employee.calculate_salary()
            print(f"Nhân sự: {current_employee.name} (Loại: {type(current_employee).__name__})")
            print(f"Mức lương cơ sở hệ thống: {current_employee.base_salary_rate:,.0f} VND")
            print(f"Số giờ làm việc tích lũy: {current_employee.working_hours} giờ")
            
            hours_pay = current_employee.working_hours * current_employee.base_salary_rate
            print(f"Lương cứng tính theo giờ: {hours_pay:,.0f} VND")
            print(f"Phụ cấp ca dạy + Hoa hồng tuyển sinh tích hợp: {salary - hours_pay:,.0f} VND")
            print(f"Tổng lương thực nhận tháng này: {salary:,.0f} VND")

        elif choice == "5":
            if not current_employee:
                print("Lỗi: Chưa có nhân sự active.")
                continue
                
            print("\n--- ĐỒNG BỘ & SO SÁNH GIỜ CÔNG (OPERATOR OVERLOADING) ---")
            print(f"Nhân sự hiện tại (A): {current_employee.name} (Giờ công: {current_employee.working_hours} giờ)")
            print("Danh sách nhân sự đối ứng trong hệ thống:")
            
            valid_candidates = [e for e in employees if e.emp_code != current_employee.emp_code]
            if not valid_candidates:
                print("Hệ thống chưa có nhân sự khác để đối ứng. (Đang dùng tài khoản mặc định RKE0099999 để test)")
                # Sử dụng lại demo data nếu danh sách trống
                from_system = employees[0]
            else:
                for idx, e in enumerate(valid_candidates):
                    print(f"{idx}. {e.emp_code} ({e.name} - Giờ công: {e.working_hours} giờ)")
                idx_choice = int(input("Chọn số thứ tự nhân sự đối ứng: "))
                from_system = valid_candidates[idx_choice]
            
            print(f"\nChọn nhân sự đối ứng (B) từ danh sách: {from_system.emp_code} ({from_system.name} - Giờ công: {from_system.working_hours} giờ)")
            
            # Thực thi Overloading an toàn qua try...except
            try:
                is_less = current_employee < from_system
                comp_result = "ÍT HƠN" if is_less else "LỚN HƠN HOẶC BẰNG"
                print(f"[Kết quả So sánh (__lt__)]: Giờ công cống hiến của nhân sự A {comp_result} nhân sự B.")
                
                total_hours = current_employee + from_system
                print(f"[Kết quả Tổng hợp (__add__)]: Tổng số giờ làm việc của cả 2 nhân sự là: {total_hours} giờ.")
                
                # Test Edge Case 3: Trực tiếp cộng với kiểu dữ liệu lạ
                print("[Thử nghiệm Edge Case 3]: Thử cộng nhân sự với chuỗi chữ 'String'...")
                result = current_employee + "String"
                if result == NotImplemented:
                    print("-> Bắt lỗi thành công: Trả về NotImplemented do không cùng kiểu BaseEmployee.")
            except TypeError:
                print("-> Hệ thống chặn xử lý ngoại lệ thành công: Không thể gộp dữ liệu không đồng nhất.")

        elif choice == "6":
            if not current_employee:
                print("Lỗi: Chưa có nhân sự active.")
                continue
                
            print("\n--- CHI TRẢ LƯƠNG QUA CỔNG ĐỐI TÁC TRUNG GIAN ---")
            print("1. Chi trả qua tài khoản Doanh nghiệp Vietcombank")
            print("2. Chi trả qua tài khoản Doanh nghiệp Techcombank")
            print("3. Thử nghiệm Cổng lỗi (Không có hàm transfer_salary)")
            
            bank_choice = input("Chọn cổng ngân hàng (1-3): ").strip()
            amount = current_employee.calculate_salary()
            
            if amount <= 0:
                amount = float(input("Lương hiện tại bằng 0, vui lòng nhập số tiền giải ngân giả định: "))
            
            try:
                if bank_choice == "1":
                    service = VietcombankCorporateService()
                    execute_payroll(service, current_employee, amount)
                elif bank_choice == "2":
                    service = TechcombankCorporateService()
                    execute_payroll(service, current_employee, amount)
                elif bank_choice == "3":
                    # Khởi tạo một class rỗng để kích hoạt lỗi Edge Case 4
                    class BrokenService: pass
                    service = BrokenService()
                    execute_payroll(service, current_employee, amount)
            except AttributeError as ae:
                print(f"[BẪY DỮ LIỆU - Edge Case 4]: {ae}")

        elif choice == "7":
            print("Cảm ơn đã sử dụng hệ thống Quản lý Nhân sự Rikkei Education Pro!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại từ 1 đến 7.")

if __name__ == "__main__":
    # Test thử nghiệm Edge Case 1: Cố tình khởi tạo lớp trừu tượng
    print("[Kiểm tra hệ thống ban đầu] Thử nghiệm khởi tạo trực tiếp BaseEmployee...")
    try:
        abstract_test = BaseEmployee("RKE1111111", "Test Error")
    except TypeError:
        print("-> [BẪY DỮ LIỆU - Edge Case 1 thành công]: Không thể khởi tạo trực tiếp lớp trừu tượng BaseEmployee.\n")
        
    main()