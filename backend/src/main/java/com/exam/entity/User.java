package com.exam.entity;

import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;
import lombok.Data;

import java.time.LocalDateTime;

@Data
@TableName("user")
public class User {
    @TableId(type = IdType.AUTO)
    private Integer id;
    
    private String username;
    
    private String password;
    
    private String realName;
    
    private String role; // 'admin', 'teacher', 'student'
    
    private String className; // for students
    
    private Integer status; // 1-normal, 0-disabled
    
    private LocalDateTime createTime;
}