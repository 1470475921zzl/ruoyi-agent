SET NAMES utf8mb4;

-- AI 知识库
drop table if exists ai_knowledge;
create table ai_knowledge (
  knowledge_id      bigint(20)      not null auto_increment comment '知识ID',
  title             varchar(100)    not null comment '标题',
  category          varchar(64)     default '' comment '分类',
  question          varchar(500)    not null comment '问题',
  answer            text            not null comment '答案',
  keywords          varchar(500)    default '' comment '关键词',
  status            char(1)         default '0' comment '状态（0正常 1停用）',
  priority          int(4)          default 0 comment '优先级',
  hit_count         bigint(20)      default 0 comment '命中次数',
  create_by         varchar(64)     default '' comment '创建者',
  create_time       datetime comment '创建时间',
  update_by         varchar(64)     default '' comment '更新者',
  update_time       datetime comment '更新时间',
  remark            varchar(500)    default '' comment '备注',
  primary key (knowledge_id)
) engine=innodb comment='AI FAQ 知识库表';

-- AI 会话
drop table if exists ai_chat_session;
create table ai_chat_session (
  session_id         bigint(20)      not null auto_increment comment '会话ID',
  title              varchar(100)    default '' comment '会话标题',
  user_id            bigint(20)      not null comment '用户ID',
  status             char(1)         default '0' comment '状态（0正常 1关闭）',
  last_message_time  datetime comment '最后消息时间',
  create_by          varchar(64)     default '' comment '创建者',
  create_time        datetime comment '创建时间',
  update_by          varchar(64)     default '' comment '更新者',
  update_time        datetime comment '更新时间',
  remark             varchar(500)    default '' comment '备注',
  primary key (session_id)
) engine=innodb comment='AI 聊天会话表';

-- AI 消息
drop table if exists ai_chat_message;
create table ai_chat_message (
  message_id          bigint(20)      not null auto_increment comment '消息ID',
  session_id          bigint(20)      not null comment '会话ID',
  role                varchar(20)     not null comment '角色（user assistant system）',
  content             text            not null comment '内容',
  source_type         varchar(50)     default '' comment '来源类型',
  source_id           bigint(20)      default null comment '来源ID',
  model_name          varchar(100)    default '' comment '模型名',
  prompt_tokens       int(11)         default 0 comment '提示 token',
  completion_tokens   int(11)         default 0 comment '回复 token',
  total_tokens        int(11)         default 0 comment '总 token',
  latency_ms          bigint(20)      default 0 comment '耗时毫秒',
  confidence          decimal(5,2)    default 0.00 comment '置信度',
  status              char(1)         default '0' comment '状态（0成功 1失败）',
  error_message       varchar(500)    default '' comment '错误信息',
  create_time         datetime comment '创建时间',
  primary key (message_id),
  key idx_ai_chat_message_session_id (session_id)
) engine=innodb comment='AI 聊天消息表';

-- AI 配置键
insert into sys_config(config_name, config_key, config_value, config_type, create_by, create_time, remark)
select 'AI 基础地址', 'ai.provider.baseUrl', '', 'N', 'admin', sysdate(), 'OpenAI 兼容接口基础地址'
where not exists (select 1 from sys_config where config_key = 'ai.provider.baseUrl');

insert into sys_config(config_name, config_key, config_value, config_type, create_by, create_time, remark)
select 'AI API Key', 'ai.provider.apiKey', '', 'N', 'admin', sysdate(), 'OpenAI 兼容接口密钥'
where not exists (select 1 from sys_config where config_key = 'ai.provider.apiKey');

insert into sys_config(config_name, config_key, config_value, config_type, create_by, create_time, remark)
select 'AI 模型', 'ai.provider.model', '', 'N', 'admin', sysdate(), 'OpenAI 兼容模型名称'
where not exists (select 1 from sys_config where config_key = 'ai.provider.model');

insert into sys_config(config_name, config_key, config_value, config_type, create_by, create_time, remark)
select 'AI 温度', 'ai.chat.temperature', '0.2', 'N', 'admin', sysdate(), '聊天温度'
where not exists (select 1 from sys_config where config_key = 'ai.chat.temperature');

insert into sys_config(config_name, config_key, config_value, config_type, create_by, create_time, remark)
select 'AI 最大 Token', 'ai.chat.maxTokens', '800', 'N', 'admin', sysdate(), '聊天最大 token'
where not exists (select 1 from sys_config where config_key = 'ai.chat.maxTokens');

insert into sys_config(config_name, config_key, config_value, config_type, create_by, create_time, remark)
select 'AI 系统提示词', 'ai.chat.systemPrompt', '你是 Ruoyi 后台客服助手，请仅根据提供的 FAQ 回答问题。', 'N', 'admin', sysdate(), '系统提示词'
where not exists (select 1 from sys_config where config_key = 'ai.chat.systemPrompt');

insert into sys_config(config_name, config_key, config_value, config_type, create_by, create_time, remark)
select 'AI 兜底回复', 'ai.chat.fallbackReply', '暂时没有找到准确答案，请联系管理员。', 'N', 'admin', sysdate(), 'FAQ 未命中时的默认回复'
where not exists (select 1 from sys_config where config_key = 'ai.chat.fallbackReply');

-- AI navigation index
drop table if exists ai_navigation_entry;
create table ai_navigation_entry (
  entry_id          bigint(20)      not null auto_increment comment '导航索引ID',
  menu_id           bigint(20)      not null comment '关联菜单ID',
  aliases           varchar(500)    default '' comment '别名，逗号分隔',
  keywords          varchar(500)    default '' comment '关键词，逗号分隔',
  purpose           varchar(500)    default '' comment '页面用途说明',
  priority          int(4)          default 0 comment '优先级',
  status            char(1)         default '0' comment '状态（0正常 1停用）',
  create_by         varchar(64)     default '' comment '创建者',
  create_time       datetime comment '创建时间',
  update_by         varchar(64)     default '' comment '更新者',
  update_time       datetime comment '更新时间',
  remark            varchar(500)    default '' comment '备注',
  primary key (entry_id),
  unique key uk_ai_navigation_entry_menu_id (menu_id)
) engine=innodb comment='AI 导航索引表';

insert into ai_navigation_entry(menu_id, aliases, keywords, purpose, priority, status, create_by, create_time, remark)
select m.menu_id, '系统设置,后台系统', '系统,后台,设置,管理', '系统管理目录，包含用户、角色、菜单、部门等后台管理入口', 90, '0', 'admin', sysdate(), '导航种子'
from sys_menu m
where m.path = 'system' and m.parent_id = 0 and not exists (select 1 from ai_navigation_entry e where e.menu_id = m.menu_id);

insert into ai_navigation_entry(menu_id, aliases, keywords, purpose, priority, status, create_by, create_time, remark)
select m.menu_id, '账号管理,用户列表,用户维护', '用户,账号,成员,人员', '维护系统用户账号、密码、状态和部门归属', 100, '0', 'admin', sysdate(), '导航种子'
from sys_menu m
where m.component = 'system/user/index' and not exists (select 1 from ai_navigation_entry e where e.menu_id = m.menu_id);

insert into ai_navigation_entry(menu_id, aliases, keywords, purpose, priority, status, create_by, create_time, remark)
select m.menu_id, '权限角色,角色配置', '角色,权限,授权', '维护角色、菜单权限和数据权限', 95, '0', 'admin', sysdate(), '导航种子'
from sys_menu m
where m.component = 'system/role/index' and not exists (select 1 from ai_navigation_entry e where e.menu_id = m.menu_id);

insert into ai_navigation_entry(menu_id, aliases, keywords, purpose, priority, status, create_by, create_time, remark)
select m.menu_id, '权限菜单,路由菜单', '菜单,路由,权限', '维护系统菜单、目录和按钮权限', 92, '0', 'admin', sysdate(), '导航种子'
from sys_menu m
where m.component = 'system/menu/index' and not exists (select 1 from ai_navigation_entry e where e.menu_id = m.menu_id);

insert into ai_navigation_entry(menu_id, aliases, keywords, purpose, priority, status, create_by, create_time, remark)
select m.menu_id, '组织架构,部门列表', '部门,组织,架构', '维护部门树和组织层级', 88, '0', 'admin', sysdate(), '导航种子'
from sys_menu m
where m.component = 'system/dept/index' and not exists (select 1 from ai_navigation_entry e where e.menu_id = m.menu_id);

insert into ai_navigation_entry(menu_id, aliases, keywords, purpose, priority, status, create_by, create_time, remark)
select m.menu_id, '岗位列表,职位管理', '岗位,职位', '维护岗位和岗位编码', 84, '0', 'admin', sysdate(), '导航种子'
from sys_menu m
where m.component = 'system/post/index' and not exists (select 1 from ai_navigation_entry e where e.menu_id = m.menu_id);

insert into ai_navigation_entry(menu_id, aliases, keywords, purpose, priority, status, create_by, create_time, remark)
select m.menu_id, '系统参数,参数配置', '参数,配置', '维护系统参数键值', 94, '0', 'admin', sysdate(), '导航种子'
from sys_menu m
where m.component = 'system/config/index' and not exists (select 1 from ai_navigation_entry e where e.menu_id = m.menu_id);

insert into ai_navigation_entry(menu_id, aliases, keywords, purpose, priority, status, create_by, create_time, remark)
select m.menu_id, '公告管理,通知列表', '通知,公告,消息', '维护通知公告内容', 82, '0', 'admin', sysdate(), '导航种子'
from sys_menu m
where m.component = 'system/notice/index' and not exists (select 1 from ai_navigation_entry e where e.menu_id = m.menu_id);

insert into ai_navigation_entry(menu_id, aliases, keywords, purpose, priority, status, create_by, create_time, remark)
select m.menu_id, '在线会话,在线账号', '在线,登录,会话', '查看当前在线用户和会话情况', 78, '0', 'admin', sysdate(), '导航种子'
from sys_menu m
where m.component = 'monitor/online/index' and not exists (select 1 from ai_navigation_entry e where e.menu_id = m.menu_id);

insert into ai_navigation_entry(menu_id, aliases, keywords, purpose, priority, status, create_by, create_time, remark)
select m.menu_id, '任务调度,定时调度', '定时任务,调度,cron', '维护和执行定时任务', 90, '0', 'admin', sysdate(), '导航种子'
from sys_menu m
where m.component = 'monitor/job/index' and not exists (select 1 from ai_navigation_entry e where e.menu_id = m.menu_id);

insert into ai_navigation_entry(menu_id, aliases, keywords, purpose, priority, status, create_by, create_time, remark)
select m.menu_id, '服务器状态,服务状态', '服务,服务器,监控', '查看服务器和 JVM 运行状态', 86, '0', 'admin', sysdate(), '导航种子'
from sys_menu m
where m.component = 'monitor/server/index' and not exists (select 1 from ai_navigation_entry e where e.menu_id = m.menu_id);

insert into ai_navigation_entry(menu_id, aliases, keywords, purpose, priority, status, create_by, create_time, remark)
select m.menu_id, 'Redis监控,缓存状态', '缓存,redis,监控', '查看 Redis 缓存运行概况', 84, '0', 'admin', sysdate(), '导航种子'
from sys_menu m
where m.component = 'monitor/cache/index' and not exists (select 1 from ai_navigation_entry e where e.menu_id = m.menu_id);

insert into ai_navigation_entry(menu_id, aliases, keywords, purpose, priority, status, create_by, create_time, remark)
select m.menu_id, 'Redis键列表,缓存键列表', '缓存列表,key列表,redis键', '查看具体缓存键和值分布', 80, '0', 'admin', sysdate(), '导航种子'
from sys_menu m
where m.component = 'monitor/cache/list' and not exists (select 1 from ai_navigation_entry e where e.menu_id = m.menu_id);

insert into ai_navigation_entry(menu_id, aliases, keywords, purpose, priority, status, create_by, create_time, remark)
select m.menu_id, '操作记录,操作查询', '操作日志,日志', '查看后台操作日志记录', 85, '0', 'admin', sysdate(), '导航种子'
from sys_menu m
where m.component = 'monitor/operlog/index' and not exists (select 1 from ai_navigation_entry e where e.menu_id = m.menu_id);

insert into ai_navigation_entry(menu_id, aliases, keywords, purpose, priority, status, create_by, create_time, remark)
select m.menu_id, '登录记录,登录查询', '登录日志,登录历史', '查看用户登录日志', 82, '0', 'admin', sysdate(), '导航种子'
from sys_menu m
where m.component = 'monitor/logininfor/index' and not exists (select 1 from ai_navigation_entry e where e.menu_id = m.menu_id);

insert into ai_navigation_entry(menu_id, aliases, keywords, purpose, priority, status, create_by, create_time, remark)
select m.menu_id, '代码工具,代码生成器', '代码生成,生成器', '通过表结构生成前后端代码', 83, '0', 'admin', sysdate(), '导航种子'
from sys_menu m
where m.component = 'tool/gen/index' and not exists (select 1 from ai_navigation_entry e where e.menu_id = m.menu_id);

insert into ai_navigation_entry(menu_id, aliases, keywords, purpose, priority, status, create_by, create_time, remark)
select m.menu_id, 'AI助手,智能客服', 'AI,客服,助手', 'AI 客服目录，包含聊天、知识库和模型配置入口', 96, '0', 'admin', sysdate(), '导航种子'
from sys_menu m
where m.path = 'ai' and m.parent_id = 0 and not exists (select 1 from ai_navigation_entry e where e.menu_id = m.menu_id);

insert into ai_navigation_entry(menu_id, aliases, keywords, purpose, priority, status, create_by, create_time, remark)
select m.menu_id, 'AI聊天,客服台', '聊天,客服,对话', '进入 AI 客服工作台并发起会话', 98, '0', 'admin', sysdate(), '导航种子'
from sys_menu m
where m.component = 'ai/chat/index' and not exists (select 1 from ai_navigation_entry e where e.menu_id = m.menu_id);

insert into ai_navigation_entry(menu_id, aliases, keywords, purpose, priority, status, create_by, create_time, remark)
select m.menu_id, 'FAQ管理,知识管理', '知识库,FAQ,问答', '维护 AI FAQ 知识库内容', 98, '0', 'admin', sysdate(), '导航种子'
from sys_menu m
where m.component = 'ai/knowledge/index' and not exists (select 1 from ai_navigation_entry e where e.menu_id = m.menu_id);

insert into ai_navigation_entry(menu_id, aliases, keywords, purpose, priority, status, create_by, create_time, remark)
select m.menu_id, 'AI设置,模型设置', '模型配置,网关配置,AI配置', '维护模型网关地址、密钥和系统提示词', 98, '0', 'admin', sysdate(), '导航种子'
from sys_menu m
where m.component = 'ai/config/index' and not exists (select 1 from ai_navigation_entry e where e.menu_id = m.menu_id);
