from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib import colors

doc = SimpleDocTemplate("智能AI工作台使用指南.pdf", pagesize=letter)
styles = getSampleStyleSheet()
story = []

title_style = ParagraphStyle(
    'CustomTitle',
    parent=styles['Heading1'],
    fontSize=24,
    textColor=colors.HexColor('#667eea'),
    spaceAfter=30,
    alignment=1
)

heading_style = ParagraphStyle(
    'CustomHeading',
    parent=styles['Heading2'],
    fontSize=16,
    textColor=colors.HexColor('#764ba2'),
    spaceBefore=20,
    spaceAfter=10
)

normal_style = ParagraphStyle(
    'CustomNormal',
    parent=styles['Normal'],
    fontSize=12,
    spaceAfter=12,
    leading=18
)

story.append(Paragraph("智能 AI 工作台 - 使用指南", title_style))
story.append(Spacer(1, 20))

story.append(Paragraph("一、项目简介", heading_style))
story.append(Paragraph(
    "智能 AI 工作台是一个功能强大的本地 AI 助手，集成了大语言模型、知识库检索和多平台支持。"
    "无论你是想进行日常对话，还是需要管理专业知识文档，这个工作台都能满足你的需求。",
    normal_style
))

story.append(Paragraph("二、主要功能", heading_style))
story.append(Paragraph(
    "1. 流式对话：支持实时的自然语言对话，让交流更加流畅自然。",
    normal_style
))
story.append(Paragraph(
    "2. PDF 知识库：可以上传 PDF 文档，系统会自动构建向量索引，支持智能问答。",
    normal_style
))
story.append(Paragraph(
    "3. 多会话管理：可以同时管理多个对话会话，方便不同话题的讨论。",
    normal_style
))
story.append(Paragraph(
    "4. 跨平台支持：提供 Web 界面、API 接口和桌面客户端多种使用方式。",
    normal_style
))

story.append(PageBreak())

story.append(Paragraph("三、快速开始", heading_style))
story.append(Paragraph(
    "1. 登录系统：使用默认账号 admin / Admin@123456 登录系统。",
    normal_style
))
story.append(Paragraph(
    "2. 开始对话：进入对话工作台，点击新建会话，输入你的问题即可开始对话。",
    normal_style
))
story.append(Paragraph(
    "3. 上传文档：进入 PDF 知识库，点击上传按钮，选择你的 PDF 文件上传。",
    normal_style
))
story.append(Paragraph(
    "4. 知识问答：上传文档后，在对话中提问相关问题，系统会从知识库中检索信息回答。",
    normal_style
))

story.append(Paragraph("四、技术架构", heading_style))
story.append(Paragraph(
    "前端：Vue 3 + TypeScript + Element Plus + Vite",
    normal_style
))
story.append(Paragraph(
    "后端：FastAPI + SQLAlchemy + LangChain + Chroma",
    normal_style
))
story.append(Paragraph(
    "模型：支持 Qwen 系列大语言模型，支持 CPU 和 GPU 运行",
    normal_style
))

story.append(PageBreak())

story.append(Paragraph("五、使用技巧", heading_style))
story.append(Paragraph(
    "1. 提问要具体：尽量使用清晰、具体的问题，这样能获得更好的回答效果。",
    normal_style
))
story.append(Paragraph(
    "2. 分批上传：如果文档很大，建议拆分成多个小文件上传，效果会更好。",
    normal_style
))
story.append(Paragraph(
    "3. 利用会话：不同主题的对话分开创建会话，方便后续查找和管理。",
    normal_style
))
story.append(Paragraph(
    "4. 检查来源：系统会显示知识来源，可以参考相关片段确认信息准确性。",
    normal_style
))

story.append(Spacer(1, 40))
story.append(Paragraph(
    "祝您使用愉快！如有问题，请查看系统设置或联系技术支持。",
    title_style
))

doc.build(story)
print("测试 PDF 文档已生成：智能AI工作台使用指南.pdf")
