package main

import (
	"fmt"
	"os"
)

func main() {
	fmt.Printf("Hello from Go! Args:%#v, Cleaner:%v\n",os.Args[1:],os.Args[1:])
}
