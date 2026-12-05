-- ============================================================
-- 作业二用到的数据库：langgraph_demo
-- 表：departments（部门，4 行）、employees（员工，12 行）
--
-- 导入方法（命令行）：
--     mysql -u root -p < langgraph_demo.sql
-- 或者在 Navicat / Workbench 里新建连接，直接运行这个脚本。
-- ============================================================

DROP DATABASE IF EXISTS langgraph_demo;
CREATE DATABASE langgraph_demo DEFAULT CHARSET utf8mb4;
USE langgraph_demo;

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ---------- 表结构：departments ----------
DROP TABLE IF EXISTS `departments`;
CREATE TABLE `departments` (
  `dept_no` varchar(10) NOT NULL,
  `dept_name` varchar(30) NOT NULL,
  PRIMARY KEY (`dept_no`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- ---------- 表结构：employees ----------
DROP TABLE IF EXISTS `employees`;
CREATE TABLE `employees` (
  `emp_no` int NOT NULL,
  `name` varchar(20) NOT NULL,
  `gender` char(1) NOT NULL,
  `hire_date` date NOT NULL,
  `dept_no` varchar(10) DEFAULT NULL,
  `salary` int DEFAULT NULL,
  PRIMARY KEY (`emp_no`),
  KEY `fk_dept` (`dept_no`),
  CONSTRAINT `fk_dept` FOREIGN KEY (`dept_no`) REFERENCES `departments` (`dept_no`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- ---------- 数据：departments（4 行）----------
INSERT INTO `departments` (`dept_no`, `dept_name`) VALUES ('d001', '研发部');
INSERT INTO `departments` (`dept_no`, `dept_name`) VALUES ('d002', '市场部');
INSERT INTO `departments` (`dept_no`, `dept_name`) VALUES ('d003', '财务部');
INSERT INTO `departments` (`dept_no`, `dept_name`) VALUES ('d004', '人力资源部');

-- ---------- 数据：employees（12 行）----------
INSERT INTO `employees` (`emp_no`, `name`, `gender`, `hire_date`, `dept_no`, `salary`) VALUES (10001, '张伟', 'M', '1986-06-26', 'd001', 62000);
INSERT INTO `employees` (`emp_no`, `name`, `gender`, `hire_date`, `dept_no`, `salary`) VALUES (10002, '李芳', 'F', '1987-11-21', 'd002', 58000);
INSERT INTO `employees` (`emp_no`, `name`, `gender`, `hire_date`, `dept_no`, `salary`) VALUES (10003, '王娜', 'F', '1986-08-28', 'd003', 66000);
INSERT INTO `employees` (`emp_no`, `name`, `gender`, `hire_date`, `dept_no`, `salary`) VALUES (10004, '刘强', 'M', '1987-12-01', 'd001', 72000);
INSERT INTO `employees` (`emp_no`, `name`, `gender`, `hire_date`, `dept_no`, `salary`) VALUES (10005, '陈静', 'F', '1989-09-12', 'd002', 54000);
INSERT INTO `employees` (`emp_no`, `name`, `gender`, `hire_date`, `dept_no`, `salary`) VALUES (10006, '杨敏', 'F', '1989-05-02', 'd003', 61000);
INSERT INTO `employees` (`emp_no`, `name`, `gender`, `hire_date`, `dept_no`, `salary`) VALUES (10007, '赵磊', 'M', '1989-02-10', 'd001', 88000);
INSERT INTO `employees` (`emp_no`, `name`, `gender`, `hire_date`, `dept_no`, `salary`) VALUES (10008, '黄洋', 'M', '1994-04-21', 'd004', 50000);
INSERT INTO `employees` (`emp_no`, `name`, `gender`, `hire_date`, `dept_no`, `salary`) VALUES (10009, '周秀', 'F', '1985-02-18', 'd002', 47000);
INSERT INTO `employees` (`emp_no`, `name`, `gender`, `hire_date`, `dept_no`, `salary`) VALUES (10010, '吴霞', 'F', '1989-11-28', 'd004', 53000);
INSERT INTO `employees` (`emp_no`, `name`, `gender`, `hire_date`, `dept_no`, `salary`) VALUES (10011, '徐军', 'M', '1990-01-22', 'd001', 70000);
INSERT INTO `employees` (`emp_no`, `name`, `gender`, `hire_date`, `dept_no`, `salary`) VALUES (10012, '孙丽', 'F', '1987-09-14', 'd002', 59000);

SET FOREIGN_KEY_CHECKS = 1;

-- 检查一下：
-- SELECT COUNT(*) FROM employees;    -- 应该 12
-- SELECT COUNT(*) FROM departments;  -- 应该 4
