"""种子数据脚本 - 创建初始管理员、部门、岗位、员工等示例数据"""
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from src.database import SessionLocal, engine, Base
from src.models.user import User
from src.models.department import Department
from src.models.position import Position
from src.models.employee import Employee
from src.models.attendance import Attendance  # noqa: F401
from src.models.leave import Leave  # noqa: F401
from src.models.salary import Salary  # noqa: F401
from src.models.performance import Performance  # noqa: F401
from src.utils.security import hash_password


def seed():
    # 创建所有表
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    try:
        # 1. 创建管理员用户
        if not db.query(User).filter(User.username == "admin").first():
            admin = User(
                username="admin",
                password_hash=hash_password("admin123"),
                real_name="系统管理员",
                role="admin",
                is_active=True,
            )
            db.add(admin)

        if not db.query(User).filter(User.username == "hr").first():
            hr_user = User(
                username="hr",
                password_hash=hash_password("hr123456"),
                real_name="张人事",
                role="hr",
                is_active=True,
            )
            db.add(hr_user)

        if not db.query(User).filter(User.username == "manager").first():
            manager_user = User(
                username="manager",
                password_hash=hash_password("mgr123456"),
                real_name="李经理",
                role="manager",
                is_active=True,
            )
            db.add(manager_user)

        if not db.query(User).filter(User.username == "employee").first():
            emp_user = User(
                username="employee",
                password_hash=hash_password("emp123456"),
                real_name="王员工",
                role="employee",
                is_active=True,
            )
            db.add(emp_user)

        db.commit()

        # 2. 创建部门
        dept_data = [
            {"name": "总公司", "parent_id": None, "leader": "系统管理员", "sort_order": 0},
            {"name": "技术部", "parent_id": None, "leader": "李经理", "sort_order": 1},
            {"name": "前端组", "parent_id": None, "leader": "赵组长", "sort_order": 1},
            {"name": "后端组", "parent_id": None, "leader": "孙组长", "sort_order": 2},
            {"name": "人力资源部", "parent_id": None, "leader": "张人事", "sort_order": 2},
            {"name": "市场部", "parent_id": None, "leader": "周总监", "sort_order": 3},
            {"name": "财务部", "parent_id": None, "leader": "吴主管", "sort_order": 4},
            {"name": "运营部", "parent_id": None, "leader": "郑主管", "sort_order": 5},
        ]

        dept_objs = []
        for d in dept_data:
            existing = db.query(Department).filter(Department.name == d["name"]).first()
            if not existing:
                dept = Department(**d)
                db.add(dept)
                db.flush()
                dept_objs.append(dept)
            else:
                dept_objs.append(existing)

        db.commit()

        # 更新子部门的 parent_id
        if len(dept_objs) >= 4:
            dept_objs[2].parent_id = dept_objs[1].id  # 前端组 -> 技术部
            dept_objs[3].parent_id = dept_objs[1].id  # 后端组 -> 技术部
            db.commit()

        # 3. 创建岗位
        pos_data = [
            {"name": "CEO", "code": "CEO", "department_id": dept_objs[0].id, "level": 10},
            {"name": "CTO", "code": "CTO", "department_id": dept_objs[1].id, "level": 9},
            {"name": "前端工程师", "code": "FE001", "department_id": dept_objs[2].id, "level": 5},
            {"name": "后端工程师", "code": "BE001", "department_id": dept_objs[3].id, "level": 5},
            {"name": "HR专员", "code": "HR001", "department_id": dept_objs[4].id, "level": 4},
            {"name": "市场经理", "code": "MK001", "department_id": dept_objs[5].id, "level": 6},
            {"name": "会计", "code": "FN001", "department_id": dept_objs[6].id, "level": 4},
            {"name": "运营专员", "code": "OP001", "department_id": dept_objs[7].id, "level": 4},
        ]

        pos_objs = []
        for p in pos_data:
            existing = db.query(Position).filter(Position.code == p["code"]).first()
            if not existing:
                pos = Position(**p)
                db.add(pos)
                db.flush()
                pos_objs.append(pos)
            else:
                pos_objs.append(existing)

        db.commit()

        # 4. 创建示例员工
        emp_data = [
            {"emp_no": "EMP001", "name": "王员工", "gender": "male", "department_id": dept_objs[2].id, "position_id": pos_objs[2].id, "phone": "13800001001", "education": "bachelor"},
            {"emp_no": "EMP002", "name": "刘开发", "gender": "male", "department_id": dept_objs[3].id, "position_id": pos_objs[3].id, "phone": "13800001002", "education": "master"},
            {"emp_no": "EMP003", "name": "陈人力", "gender": "female", "department_id": dept_objs[4].id, "position_id": pos_objs[4].id, "phone": "13800001003", "education": "bachelor"},
            {"emp_no": "EMP004", "name": "赵前端", "gender": "female", "department_id": dept_objs[2].id, "position_id": pos_objs[2].id, "phone": "13800001004", "education": "bachelor"},
            {"emp_no": "EMP005", "name": "孙后端", "gender": "male", "department_id": dept_objs[3].id, "position_id": pos_objs[3].id, "phone": "13800001005", "education": "master"},
            {"emp_no": "EMP006", "name": "周市场", "gender": "female", "department_id": dept_objs[5].id, "position_id": pos_objs[5].id, "phone": "13800001006", "education": "bachelor"},
            {"emp_no": "EMP007", "name": "吴财务", "gender": "female", "department_id": dept_objs[6].id, "position_id": pos_objs[6].id, "phone": "13800001007", "education": "bachelor"},
            {"emp_no": "EMP008", "name": "郑运营", "gender": "male", "department_id": dept_objs[7].id, "position_id": pos_objs[7].id, "phone": "13800001008", "education": "college"},
        ]

        from datetime import date

        for i, e in enumerate(emp_data):
            existing = db.query(Employee).filter(Employee.emp_no == e["emp_no"]).first()
            if not existing:
                e["hire_date"] = date(2024, 1 + i, 1 + (i % 28))
                emp = Employee(**e)
                db.add(emp)

        db.commit()

        # 关联用户和员工
        emp1 = db.query(Employee).filter(Employee.emp_no == "EMP001").first()
        emp_user = db.query(User).filter(User.username == "employee").first()
        if emp1 and emp_user:
            emp_user.employee_id = emp1.id

        hr_emp = db.query(Employee).filter(Employee.emp_no == "EMP003").first()
        hr_user = db.query(User).filter(User.username == "hr").first()
        if hr_emp and hr_user:
            hr_user.employee_id = hr_emp.id

        mgr_emp = db.query(Employee).filter(Employee.emp_no == "EMP002").first()
        mgr_user = db.query(User).filter(User.username == "manager").first()
        if mgr_emp and mgr_user:
            mgr_user.employee_id = mgr_emp.id

        db.commit()
        print("种子数据创建成功！")
        print("管理员账号: admin / admin123")
        print("HR账号: hr / hr123456")
        print("经理账号: manager / mgr123456")
        print("员工账号: employee / emp123456")

    except Exception as e:
        print(f"种子数据创建失败: {e}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed()
