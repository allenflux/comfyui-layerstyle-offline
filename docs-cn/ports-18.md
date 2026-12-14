# ComfyUI\_LayerStyle · 接线图册

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-17.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [LayerUtility: Queue Stop](#node-171) | `LayerUtility: QueueStop` | 3 / 0 | `*` |

<a name="node-171"></a>

### LayerUtility: Queue Stop

工作流标识 `LayerUtility: QueueStop`　·　菜单 `😺dzNodes/LayerUtility/SystemIO`

```mermaid
flowchart LR
    N["LayerUtility  Queue Stop"]
    A["any · *<br/>mode · COMBO<br/>stop · BOOLEAN"] -->|必填| N
    N -->|输出| Z["any · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `any` | `*` | 通配类型 |
| 必填 | `mode` | `COMBO` | `stop` / `continue` |
| 必填 | `stop` | `BOOLEAN` | 布尔值 |
| 输出 1 | `any` | `*` | 通配类型 |

[返回节点索引](../README.MD#catalog)　·　[上一页](ports-17.md)
