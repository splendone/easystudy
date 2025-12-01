-- 用户表
CREATE TABLE `user` (
  `id` INT AUTO_INCREMENT PRIMARY KEY COMMENT '用户ID',
  `username` VARCHAR(50) NOT NULL UNIQUE COMMENT '用户名',
  `password` VARCHAR(100) NOT NULL COMMENT '密码（BCrypt加密）',
  `real_name` VARCHAR(50) NOT NULL COMMENT '真实姓名',
  `role` ENUM('admin', 'teacher', 'student') NOT NULL DEFAULT 'student' COMMENT '角色',
  `class_name` VARCHAR(50) COMMENT '班级（学生用）',
  `status` TINYINT NOT NULL DEFAULT 1 COMMENT '状态：1-正常，0-禁用',
  `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 题目表
CREATE TABLE `question` (
  `id` INT AUTO_INCREMENT PRIMARY KEY COMMENT '题目ID',
  `type` ENUM('single', 'multiple', 'true_false', 'fill', 'essay') NOT NULL COMMENT '题型',
  `content` TEXT NOT NULL COMMENT '题目内容',
  `options` JSON COMMENT '选项（JSON格式）',
  `answer` TEXT NOT NULL COMMENT '标准答案',
  `score` DECIMAL(5,2) NOT NULL DEFAULT 1.00 COMMENT '分值',
  `difficulty` TINYINT DEFAULT 3 COMMENT '难度（1-5）',
  `teacher_id` INT NOT NULL COMMENT '创建教师ID',
  `status` TINYINT NOT NULL DEFAULT 0 COMMENT '状态：0-待审核，1-已审核，2-已禁用',
  `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 试卷表
CREATE TABLE `paper` (
  `id` INT AUTO_INCREMENT PRIMARY KEY COMMENT '试卷ID',
  `name` VARCHAR(100) NOT NULL COMMENT '试卷名称',
  `total_score` DECIMAL(6,2) NOT NULL DEFAULT 100.00 COMMENT '总分',
  `time_limit` INT NOT NULL DEFAULT 60 COMMENT '考试时长（分钟）',
  `question_count` INT NOT NULL DEFAULT 0 COMMENT '题目数量',
  `teacher_id` INT NOT NULL COMMENT '创建教师ID',
  `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 试卷题目关联表
CREATE TABLE `paper_question` (
  `paper_id` INT NOT NULL COMMENT '试卷ID',
  `question_id` INT NOT NULL COMMENT '题目ID',
  `order_num` INT NOT NULL COMMENT '题目顺序',
  `score` DECIMAL(5,2) NOT NULL COMMENT '该题分值',
  PRIMARY KEY (`paper_id`, `question_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 考试表
CREATE TABLE `exam` (
  `id` INT AUTO_INCREMENT PRIMARY KEY COMMENT '考试ID',
  `paper_id` INT NOT NULL COMMENT '试卷ID',
  `name` VARCHAR(100) NOT NULL COMMENT '考试名称',
  `start_time` DATETIME NOT NULL COMMENT '开始时间',
  `end_time` DATETIME NOT NULL COMMENT '结束时间',
  `duration` INT NOT NULL COMMENT '考试时长（分钟）',
  `status` TINYINT NOT NULL DEFAULT 0 COMMENT '状态：0-未开始，1-进行中，2-已结束',
  `teacher_id` INT NOT NULL COMMENT '创建教师ID',
  `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 考试学生关联表
CREATE TABLE `exam_student` (
  `exam_id` INT NOT NULL COMMENT '考试ID',
  `student_id` INT NOT NULL COMMENT '学生ID',
  `status` TINYINT NOT NULL DEFAULT 0 COMMENT '状态：0-未开始，1-进行中，2-已交卷，3-缺考',
  `start_time` DATETIME COMMENT '开始时间',
  `end_time` DATETIME COMMENT '结束时间',
  `score` DECIMAL(6,2) DEFAULT 0.00 COMMENT '得分',
  PRIMARY KEY (`exam_id`, `student_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 答题记录表
CREATE TABLE `answer_record` (
  `id` INT AUTO_INCREMENT PRIMARY KEY COMMENT '记录ID',
  `exam_id` INT NOT NULL COMMENT '考试ID',
  `student_id` INT NOT NULL COMMENT '学生ID',
  `question_id` INT NOT NULL COMMENT '题目ID',
  `answer` TEXT COMMENT '学生答案',
  `score` DECIMAL(5,2) DEFAULT 0.00 COMMENT '得分',
  `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '答题时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;