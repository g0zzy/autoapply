"""
Job Finder Agent — returns mock job listings.
"""


def find_jobs():
    return [
        {
            "title": "Senior Backend Engineer",
            "company": "Stripe",
            "location": "Remote (US)",
            "url": "https://stripe.com/jobs/1001",
            "description": (
                "We are looking for a Senior Backend Engineer to join our Payments Infrastructure team. "
                "You will design and build highly reliable distributed systems at scale. "
                "Requirements: 5+ years of Python or Go experience, strong knowledge of REST and gRPC APIs, "
                "experience with PostgreSQL and Redis, familiarity with AWS or GCP, and a track record of "
                "shipping production services. Preferred: experience with Kafka, Kubernetes, and observability tooling."
            ),
        },
        {
            "title": "Machine Learning Engineer",
            "company": "Hugging Face",
            "location": "Remote (Global)",
            "url": "https://huggingface.co/jobs/1002",
            "description": (
                "Join the Hugging Face research engineering team to build and optimize large language models. "
                "You will work closely with researchers to productionize experiments and improve model serving. "
                "Requirements: proficiency in Python, experience with PyTorch or JAX, understanding of transformer "
                "architectures, and familiarity with CUDA or distributed training. Preferred: contributions to "
                "open-source ML projects, experience with ONNX or TensorRT."
            ),
        },
        {
            "title": "Full Stack Engineer",
            "company": "Linear",
            "location": "San Francisco, CA / Remote",
            "url": "https://linear.app/jobs/1003",
            "description": (
                "Linear is hiring a Full Stack Engineer to help build the world's best project management tool. "
                "You will own features end-to-end across our React frontend and Node.js backend. "
                "Requirements: 3+ years with React and TypeScript, Node.js and GraphQL experience, PostgreSQL, "
                "strong product instincts, and attention to UI detail. Preferred: experience with real-time sync "
                "systems (CRDTs, WebSockets) and design sensibility."
            ),
        },
        {
            "title": "AI/LLM Engineer",
            "company": "Cohere",
            "location": "Toronto, Canada / Remote",
            "url": "https://cohere.com/jobs/1004",
            "description": (
                "Cohere is looking for an AI Engineer to help productionize LLM-powered features across our platform. "
                "You will build retrieval-augmented generation (RAG) pipelines, evaluation frameworks, and integrate "
                "Cohere APIs into enterprise workflows. Requirements: Python expertise, experience with vector databases "
                "(Pinecone, Weaviate, or Chroma), familiarity with LLM APIs, and ability to evaluate model outputs. "
                "Preferred: experience with LangChain or LlamaIndex, prompt engineering, and fine-tuning."
            ),
        },
        {
            "title": "Platform Engineer",
            "company": "Vercel",
            "location": "Remote (Global)",
            "url": "https://vercel.com/jobs/1005",
            "description": (
                "Vercel is hiring a Platform Engineer to work on our global edge infrastructure. "
                "You will build internal tooling, improve CI/CD pipelines, and scale our deployment systems. "
                "Requirements: strong understanding of Linux, Docker, and Kubernetes, experience with Terraform or "
                "Pulumi, proficiency in Go or Python, and experience working with CDNs and edge networks. "
                "Preferred: contributions to open-source DevOps tooling and experience with eBPF or networking internals."
            ),
        },
    ]
