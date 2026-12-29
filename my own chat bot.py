#own chat bot for student to help them with their studies and answer their questions.
print("======== Welcome to the Student Study chat Bot! ========")
import datetime
import time 

presenthour = datetime.datetime.now().hour
if 5 <= presenthour < 12:
    print("good morning")
elif 12 <= presenthour < 18:
    print("good afternoon")
else:
    print("good evening")

print("you can ask me basic question, type 'exit' to quit the bot.")


#now i make most important thing is the chat bot memory so that it can remember the previous conversation and answer the question accordingly.`

responses = {
    "hello": "hii how can i help you?",
    "what is your name": "I am your study assistant bot.",
    "what is python": "Python is a high-level, interpreted programming language known for its simplicity and readability.",
    "what is java": "Java is a high-level, class-based, object-oriented programming language that is designed to have as few implementation dependencies as possible.",
    "what is c++": "C++ is a general-purpose programming language created as an extension of the C programming language, with object-oriented features.",
    "what is javascript": "JavaScript is a versatile, high-level programming language primarily    used for web development to create interactive effects within web browsers.",
    "what is html": "HTML (Hypertext Markup Language) is the standard markup language used to create web pages and web applications.",
    "what is css": "CSS (Cascading Style Sheets) is a style sheet language used for describing the presentation of a document written in HTML or XML.",
    "what is machine learning": "Machine learning is a subset of artificial intelligence that enables systems to learn and improve from experience without being explicitly programmed.",
    "what is data science": "Data science is an interdisciplinary field that uses scientific methods, processes, algorithms, and systems to extract knowledge and insights from structured and unstructured data.",
    "what is artificial intelligence": "Artificial intelligence (AI) is the simulation of human intelligence in machines that are programmed to think and learn like humans.",
    "what is deep learning": "Deep learning is a subset of machine learning that uses neural networks with many layers to model complex patterns in data.",
    "what is neural network": "A neural network is a series of algorithms that attempt to recognize underlying relationships in a set of data through a process that mimics the way the human brain operates.",
    "what is computer vision": "Computer vision is a field of artificial intelligence that enables computers to interpret and make decisions based on visual data from the world.",
    "what is natural language processing": "Natural language processing (NLP) is a field of artificial intelligence that focuses on the interaction between computers and humans through natural language, enabling machines to understand, interpret, and respond to human language.",
    "what is reinforcement learning": "Reinforcement learning is a type of machine learning where an agent learns to make decisions by taking actions in an environment to maximize cumulative reward.",
    "what is supervised learning": "Supervised learning is a type of machine learning where the model is trained on labeled data, meaning that each training example is paired with an output label.",
    "what is unsupervised learning": "Unsupervised learning is a type of machine learning where the model is trained on unlabeled data, and it tries to find hidden patterns or intrinsic structures in the input data.",
    "what is semi-supervised learning": "Semi-supervised learning is a type of machine learning that combines a small amount of labeled data with a large amount of unlabeled data during training, which can improve learning accuracy.",
    "what is transfer learning": "Transfer learning is a machine learning technique where a model          developed for a particular task is reused as the starting point for a model on a second task, allowing knowledge gained from one task to be applied to another.",
    "what is computer graphics": "Computer graphics is a field of computer science that focuses on creating, manipulating, and representing visual images and animations using computers.",
    "what is database": "A database is an organized collection of data that can be easily accessed, managed, and updated. Databases are used to store and retrieve information efficiently.",
    "what is sql": "SQL (Structured Query Language) is a standard programming language used for managing and manipulating relational databases. It allows users to create, read, update, and delete data in a database.",
    "what is nosql": "NoSQL (Not Only SQL) is a type   of database that provides a mechanism for storage and retrieval of data that is modeled in means other than the tabular relations used in relational databases. NoSQL databases are often used for large-scale data storage and real-time web applications.",
    "what is big data": "Big data refers to extremely large datasets that may be analyzed computationally to reveal patterns, trends, and associations, especially relating to human behavior and interactions. It often requires specialized tools and techniques for processing and analysis.",
    "what is cloud computing": "Cloud computing is the delivery of computing services, including servers, storage, databases, networking, software, and more, over the internet (the cloud). It allows for flexible resources, scalability, and cost savings by enabling users to access and use computing resources on-demand without the need for physical infrastructure.",
    "what is internet of things": "The Internet of Things (IoT) refers to the network of physical objects, or 'things,' embedded with sensors, software, and other technologies that enable them to connect and exchange data with other devices and systems over the internet. IoT allows for real-time monitoring, automation, and improved decision-making across various industries.",
    "what is blockchain": "Blockchain is a decentralized and distributed digital ledger technology that records transactions across multiple computers in a secure, transparent, and tamper-resistant manner. It enables the creation of trustless systems where participants can verify and validate transactions without the need for intermediaries.",
    "what is cryptocurrency": "Cryptocurrency is a digital or virtual form of currency that uses cryptography for security and operates independently of a central authority, such as a government or bank. Cryptocurrencies leverage blockchain technology to enable secure, transparent, and decentralized transactions.",
    "what is bitcoin": "Bitcoin is a decentralized digital currency, also known as a cryptocurrency, that was invented in 2008 by an unknown person or group of people using the pseudonym Satoshi Nakamoto. It allows for peer-to-peer transactions without the need for intermediaries, and it operates on a blockchain ledger.",
    "what is ethereum": "Ethereum is an open-source, blockchain-based platform that enables developers to build and deploy decentralized applications (dApps) and smart contracts. It was proposed by Vitalik Buterin in 2013 and launched in 2015. Ethereum's native cryptocurrency is called Ether (ETH), which is used to facilitate transactions and computational services on the network.",
    "what is smart contract": "A smart contract is a self-executing contract       with the terms of the agreement directly written into code. It automatically enforces and executes the contract's terms when predefined conditions are met, without the need for intermediaries. Smart contracts are commonly used in blockchain platforms like Ethereum to facilitate secure and transparent transactions.",
    "what is web development": "Web development is the process of creating and maintaining websites and web applications. It involves various aspects, including web design, front-end development (user interface), back-end development (server-side logic), database management, and deployment. Web developers use programming languages, frameworks, and tools to build functional and visually appealing websites that can be accessed through web browsers.",
    'what is front-end development': "Front-end development refers to the practice of creating the user interface and user experience of a website or web application. It involves designing and implementing the visual elements that users interact with directly, such as layouts, buttons, forms, and navigation menus. Front-end developers use technologies like HTML, CSS, and JavaScript to build responsive and interactive web pages that work across different devices and browsers.",
    'what is back-end development': "Back-end development refers to the server-side of web development, focusing on the functionality and logic that powers a website or web application. It involves managing databases, server configurations, APIs (Application Programming Interfaces), and server-side programming languages to handle data processing, authentication, and business logic. Back-end developers work with technologies like Node.js, Python, Ruby, PHP, and databases like MySQL or MongoDB to ensure that the front-end can communicate effectively with the server and provide a seamless user experience.",
    'what is full-stack development': "Full-stack development refers to the practice of working on both the front-end and back-end aspects of web development. Full-stack developers have the skills and knowledge to handle all layers of a web application, from designing the user interface to managing server-side logic and databases. They are proficient in multiple programming languages, frameworks, and tools, allowing them to build complete web applications that function seamlessly across the entire technology stack.",
    'what is api': "An API (Application Programming Interface) is a set of rules and protocols that allows different software applications to communicate and interact with each other. APIs define how requests and responses should be structured, enabling developers to access specific functionalities or data from external services, libraries, or platforms without needing to understand the underlying implementation details. APIs are commonly used in web development, mobile app development, and cloud services to facilitate integration and interoperability between different systems.",
    "what is rest api": "A REST API (Representational State Transfer Application Programming Interface) is a type of API that follows the principles of REST architecture. It uses standard HTTP methods (GET, POST, PUT, DELETE) to perform operations on resources, which are represented by URLs. REST APIs are stateless, meaning that each request from a client to the server must contain all the information needed to understand and process the request. REST APIs are widely used in web development for building scalable and efficient web services.",
    "what is soler cell ": "A solar cell, also known as a photovoltaic cell, is a device that converts sunlight directly into electricity through the photovoltaic effect. Solar cells are made of semiconductor materials, such as silicon, that absorb photons from sunlight and release electrons, generating an electric current. Solar cells are commonly used in solar panels to harness renewable energy from the sun for residential, commercial, and industrial applications.",
    "what is renewable energy": "Renewable energy refers to energy derived from natural resources that are replenished on a human timescale, such as sunlight, wind, rain, tides, waves, and geothermal heat. Unlike fossil fuels, which are finite and contribute to environmental pollution, renewable energy sources are sustainable and have a lower environmental impact. Common forms of renewable energy include solar power, wind power, hydroelectric power, biomass energy, and geothermal energy.",
    "what is non-renewable energy": "Non-renewable energy refers to energy derived from finite resources that cannot be replenished on a human timescale. These resources include fossil fuels such as coal, oil, and natural gas, as well as nuclear fuels like uranium. Non-renewable energy sources are typically extracted from the Earth and are used to generate electricity, heat, and fuel for transportation. The consumption of non-renewable energy contributes to environmental pollution, greenhouse gas emissions, and climate change, making the transition to renewable energy sources increasingly important for sustainability.",
}

# Response function to get the bot's reply based on user input.

def getresponsebot(user_question):
    user_question = user_question.lower()

    for each_key, response in responses.items():
        if each_key in user_question:
            return response

    return "bro i dont know about it"

while True:
    user_input = input("You: ").strip()

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    print("Bot:", getresponsebot(user_input))
