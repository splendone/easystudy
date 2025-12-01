package com.exam.service;

import com.baomidou.mybatisplus.extension.service.IService;
import com.exam.entity.User;

public interface UserService extends IService<User> {
    User findByUsername(String username);
    boolean authenticate(String username, String password);
    User registerUser(String username, String password, String realName, String role, String className);
}