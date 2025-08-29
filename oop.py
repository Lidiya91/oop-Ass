<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>OOP Programming Demo</title>
    <style>
        :root {
            --primary: #4361ee;
            --secondary: #3a0ca3;
            --accent: #7209b7;
            --light: #f8f9fa;
            --dark: #212529;
            --success: #4cc9f0;
            --warning: #f72585;
        }
        
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }
        
        body {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: var(--light);
            line-height: 1.6;
            padding: 20px;
            min-height: 100vh;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
        }
        
        header {
            text-align: center;
            margin-bottom: 40px;
            padding: 20px;
        }
        
        h1 {
            font-size: 3rem;
            margin-bottom: 10px;
            text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);
        }
        
        h2 {
            font-size: 2rem;
            margin: 25px 0 15px;
            color: var(--success);
        }
        
        h3 {
            font-size: 1.5rem;
            margin: 20px 0 10px;
            color: var(--accent);
        }
        
        p {
            margin-bottom: 15px;
            font-size: 1.1rem;
        }
        
        .card {
            background: rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(10px);
            border-radius: 15px;
            padding: 25px;
            margin-bottom: 30px;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
            border: 1px solid rgba(255, 255, 255, 0.18);
        }
        
        .grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 30px;
        }
        
        .code-container {
            background: rgba(0, 0, 0, 0.3);
            border-radius: 10px;
            padding: 15px;
            margin: 15px 0;
            overflow-x: auto;
        }
        
        pre {
            white-space: pre-wrap;
            font-family: 'Courier New', Courier, monospace;
            line-height: 1.5;
        }
        
        .btn {
            background: var(--primary);
            color: white;
            border: none;
            padding: 12px 25px;
            border-radius: 50px;
            cursor: pointer;
            font-size: 1rem;
            font-weight: 600;
            transition: all 0.3s ease;
            margin: 10px 5px;
        }
        
        .btn:hover {
            background: var(--secondary);
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(0, 0, 0, 0.3);
        }
        
        .output {
            background: rgba(0, 0, 0, 0.5);
            border-radius: 10px;
            padding: 20px;
            margin-top: 20px;
            min-height: 150px;
            max-height: 300px;
            overflow-y: auto;
        }
        
        .smartphone {
            display: flex;
            align-items: center;
            background: rgba(255, 255, 255, 0.15);
            border-radius: 15px;
            padding: 15px;
            margin: 10px 0;
        }
        
        .smartphone-img {
            width: 80px;
            height: 80px;
            background: var(--dark);
            border-radius: 12px;
            margin-right: 15px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 2rem;
        }
        
        .animal {
            display: inline-block;
            background: rgba(255, 255, 255, 0.15);
            border-radius: 15px;
            padding: 15px;
            margin: 10px;
            text-align: center;
            width: 150px;
        }
        
        .animal-icon {
            font-size: 2.5rem;
            margin-bottom: 10px;
        }
        
        @media (max-width: 900px) {
            .grid {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>Object-Oriented Programming Demo</h1>
            <p>Exploring Classes, Inheritance, and Polymorphism in JavaScript</p>
        </header>
        
        <div class="grid">
            <div class="card">
                <h2>Assignment 1: Smartphone Class</h2>
                <p>Design a Smartphone class with attributes and methods, then create specialized smartphone types.</p>
                
                <div class="code-container">
                    <pre>class Smartphone {
    constructor(brand, model, storage, color) {
        this.brand = brand;
        this.model = model;
        this.storage = storage;
        this.color = color;
        this.isOn = false;
    }
    
    powerOn() {
        this.isOn = true;
        return `${this.brand} ${this.model} is now powered on.`;
    }
    
    powerOff() {
        this.isOn = false;
        return `${this.brand} ${this.model} is now powered off.`;
    }
    
    takePhoto() {
        return `Photo taken with ${this.brand} ${this.model}.`;
    }
}

class GamingPhone extends Smartphone {
    constructor(brand, model, storage, color, gpu) {
        super(brand, model, storage, color);
        this.gpu = gpu;
        this.isGamingMode = false;
    }
    
    toggleGamingMode() {
        this.isGamingMode = !this.isGamingMode;
        return `Gaming mode ${this.isGamingMode ? 'enabled' : 'disabled'}.`;
    }
}

class CameraPhone extends Smartphone {
    constructor(brand, model, storage, color, resolution) {
        super(brand, model, storage, color);
        this.resolution = resolution;
    }
    
    takePhoto() {
        return `High-quality ${this.resolution} photo taken with ${this.brand} ${this.model}.`;
    }
    
    recordVideo() {
        return `Recording video in ${this.resolution} with ${this.brand} ${this.model}.`;
    }
}</pre>
                </div>
                
                <button class="btn" onclick="demoSmartphone()">Demo Smartphone</button>
                <button class="btn" onclick="demoGamingPhone()">Demo Gaming Phone</button>
                <button class="btn" onclick="demoCameraPhone()">Demo Camera Phone</button>
                
                <div class="output" id="smartphone-output">
                    <p>Output will appear here...</p>
                </div>
            </div>
            
            <div class="card">
                <h2>Assignment 2: Polymorphism Challenge</h2>
                <p>Create animals with a move() method that each behaves differently.</p>
                
                <div class="code-container">
                    <pre>class Animal {
    constructor(name, habitat) {
        this.name = name;
        this.habitat = habitat;
    }
    
    move() {
        return `${this.name} is moving.`;
    }
    
    speak() {
        return `${this.name} makes a sound.`;
    }
}

class Fish extends Animal {
    constructor(name) {
        super(name, "water");
    }
    
    move() {
        return `${this.name} is swimming in the ${this.habitat}.`;
    }
    
    speak() {
        return `${this.name} says glub glub.`;
    }
}

class Bird extends Animal {
    constructor(name) {
        super(name, "sky");
    }
    
    move() {
        return `${this.name} is flying through the ${this.habitat}.`;
    }
    
    speak() {
        return `${this.name} says tweet tweet.`;
    }
}

class Snake extends Animal {
    constructor(name) {
        super(name, "land");
    }
    
    move() {
        return `${this.name} is slithering on the ${this.habitat}.`;
    }
    
    speak() {
        return `${this.name} says hiss hiss.`;
    }
}</pre>
                </div>
                
                <button class="btn" onclick="demoPolymorphism()">Demo Polymorphism</button>
                <button class="btn" onclick="addAnimal()">Add Random Animal</button>
                
                <div class="output" id="polymorphism-output">
                    <p>Output will appear here...</p>
                </div>
            </div>
        </div>
        
        <div class="card">
            <h2>OOP Concepts Explained</h2>
            
            <h3>Encapsulation</h3>
            <p>Binding together data and functions that manipulate that data. Our smartphone classes encapsulate properties like brand, model and methods like powerOn().</p>
            
            <h3>Inheritance</h3>
            <p>Allowing a class to inherit properties and methods from a parent class. GamingPhone and CameraPhone inherit from the Smartphone class.</p>
            
            <h3>Polymorphism</h3>
            <p>The ability to call the same method on different objects and have each object respond in its own way. Each animal has a move() method that behaves differently.</p>
            
            <h3>Abstraction</h3>
            <p>Hiding complex implementation details and showing only essential features. The user doesn't need to know how powerOn() works internally, just what it does.</p>
        </div>
    </div>

    <script>
        // Assignment 1: Smartphone Class
        class Smartphone {
            constructor(brand, model, storage, color) {
                this.brand = brand;
                this.model = model;
                this.storage = storage;
                this.color = color;
                this.isOn = false;
            }
            
            powerOn() {
                this.isOn = true;
                return `${this.brand} ${this.model} is now powered on.`;
            }
            
            powerOff() {
                this.isOn = false;
                return `${this.brand} ${this.model} is now powered off.`;
            }
            
            takePhoto() {
                return `Photo taken with ${this.brand} ${this.model}.`;
            }
            
            getInfo() {
                return `${this.brand} ${this.model} (${this.color}, ${this.storage}GB) - ${this.isOn ? 'Powered On' : 'Powered Off'}`;
            }
        }

        class GamingPhone extends Smartphone {
            constructor(brand, model, storage, color, gpu) {
                super(brand, model, storage, color);
                this.gpu = gpu;
                this.isGamingMode = false;
            }
            
            toggleGamingMode() {
                this.isGamingMode = !this.isGamingMode;
                return `Gaming mode ${this.isGamingMode ? 'enabled' : 'disabled'}.`;
            }
            
            getInfo() {
                return `${super.getInfo()} - GPU: ${this.gpu} - Gaming Mode: ${this.isGamingMode ? 'On' : 'Off'}`;
            }
        }

        class CameraPhone extends Smartphone {
            constructor(brand, model, storage, color, resolution) {
                super(brand, model, storage, color);
                this.resolution = resolution;
            }
            
            takePhoto() {
                return `High-quality ${this.resolution} photo taken with ${this.brand} ${this.model}.`;
            }
            
            recordVideo() {
                return `Recording video in ${this.resolution} with ${this.brand} ${this.model}.`;
            }
            
            getInfo() {
                return `${super.getInfo()} - Camera: ${this.resolution}`;
            }
        }

        // Assignment 2: Polymorphism with Animals
        class Animal {
            constructor(name, habitat) {
                this.name = name;
                this.habitat = habitat;
            }
            
            move() {
                return `${this.name} is moving.`;
            }
            
            speak() {
                return `${this.name} makes a sound.`;
            }
        }

        class Fish extends Animal {
            constructor(name) {
                super(name, "water");
            }
            
            move() {
                return `${this.name} is swimming in the ${this.habitat}.`;
            }
            
            speak() {
                return `${this.name} says glub glub.`;
            }
        }

        class Bird extends Animal {
            constructor(name) {
                super(name, "sky");
            this.wingSpan = (Math.random() * 100 + 50).toFixed(0); // Random wingspan between 50-150
            this.canFly = true;
            this.isFlying = false;
            this.flySpeed = (Math.random() * 30 + 10).toFixed(0); // Random speed between 10-40
        }
            
            move() {
                this.isFlying = !this.isFlying;
                const action = this.isFlying ? "flying" : "perching";
                return `${this.name} is ${action} through the ${this.habitat} at ${this.flySpeed} km/h.`;
            }
            
            speak() {
                return `${this.name} says tweet tweet.`;
            }
            
            getInfo() {
                return `${this.name} (Bird) - Wing Span: ${this.wingSpan}cm - Can Fly: ${this.canFly}`;
            }
        }

        class Snake extends Animal {
            constructor(name) {
                super(name, "land");
                this.length = (Math.random() * 300 + 50).toFixed(0); // Random length between 50-350
                this.isVenomous = Math.random() > 0.7; // 30% chance of being venomous
            }
            
            move() {
                return `${this.name} is slithering on the ${this.habitat}.`;
            }
            
            speak() {
                return `${this.name} says hiss hiss.`;
            }
            
            getInfo() {
                return `${this.name} (Snake) - Length: ${this.length}cm - Venomous: ${this.isVenomous ? 'Yes' : 'No'}`;
            }
        }

        // Demo Functions
        function demoSmartphone() {
            const output = document.getElementById('smartphone-output');
            output.innerHTML = '<p>Creating a basic smartphone...</p>';
            
            const phone = new Smartphone('Apple', 'iPhone 14', 128, 'Midnight');
            
            setTimeout(() => {
                output.innerHTML += `<p>${phone.getInfo()}</p>`;
            }, 800);
            
            setTimeout(() => {
                output.innerHTML += `<p>${phone.powerOn()}</p>`;
            }, 1600);
            
            setTimeout(() => {
                output.innerHTML += `<p>${phone.takePhoto()}</p>`;
            }, 2400);
            
            setTimeout(() => {
                output.innerHTML += `<p>${phone.powerOff()}</p>`;
            }, 3200);
        }

        function demoGamingPhone() {
            const output = document.getElementById('smartphone-output');
            output.innerHTML = '<p>Creating a gaming smartphone...</p>';
            
            const phone = new GamingPhone('ASUS', 'ROG Phone 6', 256, 'Black', 'Adreno 730');
            
            setTimeout(() => {
                output.innerHTML += `<p>${phone.getInfo()}</p>`;
            }, 800);
            
            setTimeout(() => {
                output.innerHTML += `<p>${phone.powerOn()}</p>`;
            }, 1600);
            
            setTimeout(() => {
                output.innerHTML += `<p>${phone.toggleGamingMode()}</p>`;
            }, 2400);
            
            setTimeout(() => {
                output.innerHTML += `<p>${phone.takePhoto()}</p>`;
            }, 3200);
        }

        function demoCameraPhone() {
            const output = document.getElementById('smartphone-output');
            output.innerHTML = '<p>Creating a camera smartphone...</p>';
            
            const phone = new CameraPhone('Samsung', 'Galaxy S23 Ultra', 512, 'Burgundy', '200MP');
            
            setTimeout(() => {
                output.innerHTML += `<p>${phone.getInfo()}</p>`;
            }, 800);
            
            setTimeout(() => {
                output.innerHTML += `<p>${phone.powerOn()}</p>`;
            }, 1600);
            
            setTimeout(() => {
                output.innerHTML += `<p>${phone.takePhoto()}</p>`;
            }, 2400);
            
            setTimeout(() => {
                output.innerHTML += `<p>${phone.recordVideo()}</p>`;
            }, 3200);
        }

        function demoPolymorphism() {
            const output = document.getElementById('polymorphism-output');
            output.innerHTML = '<p>Demonstrating polymorphism with animals...</p>';
            
            const animals = [
                new Fish('Nemo'),
                new Bird('Tweety'),
                new Snake('Viper')
            ];
            
            let delay = 800;
            
            animals.forEach(animal => {
                setTimeout(() => {
                    output.innerHTML += `<p>${animal.move()}</p>`;
                }, delay);
                
                setTimeout(() => {
                    output.innerHTML += `<p>${animal.speak()}</p>`;
                }, delay + 800);
                
                delay += 1600;
            });
        }

        function addAnimal() {
            const output = document.getElementById('polymorphism-output');
            const animals = [
                new Bird(`Bird_${Math.floor(Math.random() * 1000)}`),
                new Snake(`Snake_${Math.floor(Math.random() * 1000)}`),
                new Fish(`Fish_${Math.floor(Math.random() * 1000)}`)
            ];
            
            const animal = animals[Math.floor(Math.random() * animals.length)];
            
            output.innerHTML += `<p>Created new animal: ${animal.getInfo ? animal.getInfo() : animal.name}</p>`;
            output.innerHTML += `<p>${animal.move()}</p>`;
            output.innerHTML += `<p>${animal.speak()}</p>`;
        }
    </script>
</body>
</html>