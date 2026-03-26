SET NAMES utf8mb4;

-- 一级目录
insert into sys_menu(menu_id, menu_name, parent_id, order_num, path, component, query, route_name, is_frame, is_cache, menu_type, visible, status, perms, icon, create_by, create_time, update_by, update_time, remark)
select 2000, 'AI客服', 0, 5, 'ai', null, '', '', 1, 0, 'M', '0', '0', '', 'chat-dot-round', 'admin', sysdate(), '', null, 'AI 客服目录'
where not exists (select 1 from sys_menu where menu_id = 2000);

-- 二级菜单
insert into sys_menu(menu_id, menu_name, parent_id, order_num, path, component, query, route_name, is_frame, is_cache, menu_type, visible, status, perms, icon, create_by, create_time, update_by, update_time, remark)
select 2001, '客服工作台', 2000, 1, 'chat', 'ai/chat/index', '', 'AiChat', 1, 0, 'C', '0', '0', 'ai:chat:list', 'message', 'admin', sysdate(), '', null, 'AI 客服工作台'
where not exists (select 1 from sys_menu where menu_id = 2001);

insert into sys_menu(menu_id, menu_name, parent_id, order_num, path, component, query, route_name, is_frame, is_cache, menu_type, visible, status, perms, icon, create_by, create_time, update_by, update_time, remark)
select 2002, '知识库管理', 2000, 2, 'knowledge', 'ai/knowledge/index', '', 'AiKnowledge', 1, 0, 'C', '0', '0', 'ai:knowledge:list', 'dict', 'admin', sysdate(), '', null, 'AI FAQ 管理'
where not exists (select 1 from sys_menu where menu_id = 2002);

insert into sys_menu(menu_id, menu_name, parent_id, order_num, path, component, query, route_name, is_frame, is_cache, menu_type, visible, status, perms, icon, create_by, create_time, update_by, update_time, remark)
select 2003, '模型配置', 2000, 3, 'config', 'ai/config/index', '', 'AiConfig', 1, 0, 'C', '0', '0', 'ai:config:query', 'edit', 'admin', sysdate(), '', null, 'AI 模型配置'
where not exists (select 1 from sys_menu where menu_id = 2003);

-- 按钮权限
insert into sys_menu select 2100, '知识查询', 2002, 1, '#', '', '', '', 1, 0, 'F', '0', '0', 'ai:knowledge:query', '#', 'admin', sysdate(), '', null, ''
where not exists (select 1 from sys_menu where menu_id = 2100);
insert into sys_menu select 2101, '知识新增', 2002, 2, '#', '', '', '', 1, 0, 'F', '0', '0', 'ai:knowledge:add', '#', 'admin', sysdate(), '', null, ''
where not exists (select 1 from sys_menu where menu_id = 2101);
insert into sys_menu select 2102, '知识修改', 2002, 3, '#', '', '', '', 1, 0, 'F', '0', '0', 'ai:knowledge:edit', '#', 'admin', sysdate(), '', null, ''
where not exists (select 1 from sys_menu where menu_id = 2102);
insert into sys_menu select 2103, '知识删除', 2002, 4, '#', '', '', '', 1, 0, 'F', '0', '0', 'ai:knowledge:remove', '#', 'admin', sysdate(), '', null, ''
where not exists (select 1 from sys_menu where menu_id = 2103);
insert into sys_menu select 2104, '聊天发送', 2001, 1, '#', '', '', '', 1, 0, 'F', '0', '0', 'ai:chat:send', '#', 'admin', sysdate(), '', null, ''
where not exists (select 1 from sys_menu where menu_id = 2104);
insert into sys_menu select 2105, '配置查询', 2003, 1, '#', '', '', '', 1, 0, 'F', '0', '0', 'ai:config:query', '#', 'admin', sysdate(), '', null, ''
where not exists (select 1 from sys_menu where menu_id = 2105);
insert into sys_menu select 2106, '配置修改', 2003, 2, '#', '', '', '', 1, 0, 'F', '0', '0', 'ai:config:edit', '#', 'admin', sysdate(), '', null, ''
where not exists (select 1 from sys_menu where menu_id = 2106);

-- 管理员角色授权
insert into sys_role_menu(role_id, menu_id)
select 1, 2000 where not exists (select 1 from sys_role_menu where role_id = 1 and menu_id = 2000);
insert into sys_role_menu(role_id, menu_id)
select 1, 2001 where not exists (select 1 from sys_role_menu where role_id = 1 and menu_id = 2001);
insert into sys_role_menu(role_id, menu_id)
select 1, 2002 where not exists (select 1 from sys_role_menu where role_id = 1 and menu_id = 2002);
insert into sys_role_menu(role_id, menu_id)
select 1, 2003 where not exists (select 1 from sys_role_menu where role_id = 1 and menu_id = 2003);
insert into sys_role_menu(role_id, menu_id)
select 1, 2100 where not exists (select 1 from sys_role_menu where role_id = 1 and menu_id = 2100);
insert into sys_role_menu(role_id, menu_id)
select 1, 2101 where not exists (select 1 from sys_role_menu where role_id = 1 and menu_id = 2101);
insert into sys_role_menu(role_id, menu_id)
select 1, 2102 where not exists (select 1 from sys_role_menu where role_id = 1 and menu_id = 2102);
insert into sys_role_menu(role_id, menu_id)
select 1, 2103 where not exists (select 1 from sys_role_menu where role_id = 1 and menu_id = 2103);
insert into sys_role_menu(role_id, menu_id)
select 1, 2104 where not exists (select 1 from sys_role_menu where role_id = 1 and menu_id = 2104);
insert into sys_role_menu(role_id, menu_id)
select 1, 2105 where not exists (select 1 from sys_role_menu where role_id = 1 and menu_id = 2105);
insert into sys_role_menu(role_id, menu_id)
select 1, 2106 where not exists (select 1 from sys_role_menu where role_id = 1 and menu_id = 2106);
