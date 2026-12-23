# PM flake8 checker

把 PlayetMgr backend（下称 backend）的代码家规编码为 flake8 规则的插件。本词汇表固定规则讨论中容易混用的术语。

## Language

**Plugin**: flake8 加载的单元，code prefix 为 `PM`，本工程只有一个。它承载全部 **Rule**。
_Avoid_: checker、extension

**Rule**: 一条 PM 码对应的检查（PM101、PM102、PM103、PM302），一码一消息，对应 backend **House style** 中的一条约定。
_Avoid_: check、validator

**Route**: 被 `@<route object>.<http-method>(...)` 装饰的函数，是 MCP 工具的来源。
_Avoid_: endpoint、handler、view

**Route object**: 持有 HTTP 方法装饰器、可用来定义 **Route** 的对象，如 `app`、`router`。
_Avoid_: app、router（单独使用时）

**Model layer**: 数据库会话的唯一归属层，即 backend 的 `app/data/model/`。
_Avoid_: data layer、DAL

**Interface data type**: API 请求/响应载荷的类型；必须是 dataclass，禁止 pydantic BaseModel。
_Avoid_: schema、model、DTO

**House style**: backend 的 `AGENTS.md` 规定、并被本插件 **Rule** 编码的约定集合（camelCase 命名、英文日志、dataclass 接口类型等）。
_Avoid_: convention、coding style、lint rules
