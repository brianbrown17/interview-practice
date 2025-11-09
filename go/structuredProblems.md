Here are some sample interview problems based on your description for Go (Golang):
### 1. **Enhance a Simple HTTP Server**
   **Problem:**  
   You're given a basic Go HTTP server that responds with a static message. Modify it to:
   - Accept dynamic parameters in the URL (e.g., `/greet/{name}`).
   - If the `name` parameter is provided, respond with a personalized greeting ("Hello, {name}!").
   - If the `name` is not provided, respond with a generic greeting ("Hello, Guest!").
   - Add logging to track each request (e.g., method, path, and timestamp).
   **Boilerplate Code:**  
   ```go
   package main
   import (
       "fmt"
       "net/http"
   )
   func main() {
       http.HandleFunc("/", func(w http.ResponseWriter, r *http.Request) {
           fmt.Fprintln(w, "Hello, World!")
       })
       http.ListenAndServe(":8080", nil)
   }
   ```
### 2. **Enhance a File Reading Application**
   **Problem:**  
   You're given a Go program that reads the contents of a file and outputs it. Modify it to:
   - Handle different file encodings (e.g., UTF-8, UTF-16).
   - Add error handling for invalid file paths or unsupported encodings.
   - Count and display the number of words in the file after reading it.
   - Output both the content and word count in a formatted manner.
   **Boilerplate Code:**  
   ```go
   package main
   import (
       "fmt"
       "io/ioutil"
       "log"
   )
   func main() {
       data, err := ioutil.ReadFile("sample.txt")
       if err != nil {
           log.Fatal(err)
       }
       fmt.Println(string(data))
   }
   ```
### 3. **Modify a Basic Struct to Handle Different Data Types**
   **Problem:**  
   You're given a struct representing a `Person` and some methods to manipulate it. The task is to:
   - Modify the struct to accept both string and integer data types for the `age` field, so that it can handle age as a string (e.g., `"twenty-five"`) or an integer (e.g., `25`).
   - Add validation logic to ensure that if the `age` is provided as a string, it must be a valid integer or age-related string (e.g., `"25"`, `"twenty-five"`).
   - Update the `String()` method of the struct to return a human-readable description.
   **Boilerplate Code:**  
   ```go
   package main
   import (
       "fmt"
   )
   type Person struct {
       Name string
       Age  int
   }
   func (p *Person) String() string {
       return fmt.Sprintf("%s is %d years old.", p.Name, p.Age)
   }
   func main() {
       person := Person{Name: "Alice", Age: 25}
       fmt.Println(person)
   }
   ```
### 4. **Extend a Simple In-Memory Database**
   **Problem:**  
   You're given a basic in-memory key-value store implemented with a map. Enhance it by:
   - Adding functionality to support basic CRUD operations: `Create`, `Read`, `Update`, and `Delete`.
   - Implement an `Exists` method that checks if a key exists.
   - Introduce a method to display all current key-value pairs in the store.
   - Add concurrency support using mutexes to ensure safe access to the data.
   **Boilerplate Code:**  
   ```go
   package main
   import "fmt"
   type Store struct {
       data map[string]string
   }
   func NewStore() *Store {
       return &Store{data: make(map[string]string)}
   }
   func (s *Store) Get(key string) string {
       return s.data[key]
   }
   func main() {
       store := NewStore()
       store.data["key1"] = "value1"
       fmt.Println(store.Get("key1"))
   }
   ```
### 5. **Modify a Basic Command-Line Application**
   **Problem:**  
   You're given a Go application that accepts command-line arguments and prints a greeting. Enhance the app to:
   - Accept an optional flag `--lang` to print the greeting in a different language (`"en"` for English, `"es"` for Spanish, `"fr"` for French, etc.).
   - If no `--lang` flag is provided, the app should default to English.
   - Display usage instructions if an invalid flag is passed.
   **Boilerplate Code:**  
   ```go
   package main
   import (
       "flag"
       "fmt"
   )
   func main() {
       lang := flag.String("lang", "en", "Language for greeting")
       flag.Parse()
       if *lang == "en" {
           fmt.Println("Hello!")
       } else if *lang == "es" {
           fmt.Println("¡Hola!")
       } else if *lang == "fr" {
           fmt.Println("Bonjour!")
       } else {
           fmt.Println("Invalid language. Use --lang to specify a language (en, es, fr).")
       }
   }
   ```
