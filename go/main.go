package main

import (
	"fmt"
	"slices"
)

// Requirements

// Parking lot should indicate taken spots (including types), open spots (icluding types), car

func bSearch(leftInd int, rightInd int, searchArr *[]int, targetValue int) (int, bool) {
	fmt.Println("searching for", targetValue)

	for leftInd < rightInd {
		middle := (rightInd + leftInd) / 2
		fmt.Println("middle", middle, (*searchArr)[middle])
		if (*searchArr)[middle] == targetValue {
			fmt.Println("found")
			return middle, true
		} else if (*searchArr)[middle] < targetValue {
			leftInd = middle + 1
		} else {
			rightInd = middle - 1
		}
	}
	return -1, true
}

func main() {
	arr := []int{2, 6, 2, 6, 7, 2, 1, 15, 7, 12, 5, 7}
	slices.Sort(arr)
	fmt.Println(arr)
	_, _ = bSearch(0, len(arr)-1, &arr, 12)
}

// type Node struct {
// 	root     bool
// 	value    string
// 	children [](*Node)
// }

// func childrenContainValue(letter string, childNodes [](*Node)) (bool, *Node) {
// 	for _, c := range childNodes {
// 		if c.value == letter {
// 			return true, c
// 		}
// 	}
// 	return false, nil
// }

// func addToTrie(trie *Node, addString string) {
// 	pointer := trie
// 	for _, letter := range addString {
// 		ok, tmp := childrenContainValue(string(letter), pointer.children)
// 		if ok {
// 			fmt.Println("found letter", string(letter), "in parent", pointer.value, "children", pointer.children)
// 			pointer = tmp
// 		} else {
// 			new := &Node{
// 				root:     false,
// 				value:    string(letter),
// 				children: [](*Node){},
// 			}
// 			pointer.children = append(pointer.children, new)
// 			fmt.Println("adding letter", string(letter), "to parent", pointer.value)
// 			pointer = new
// 		}
// 	}
// }

// func main() {
// 	trie := &Node{
// 		root:     true,
// 		value:    "",
// 		children: [](*Node){},
// 	}
// 	addString := "catty"
// 	addToTrie(trie, addString)
// 	fmt.Println()
// 	addToTrie(trie, "cat")
// 	addToTrie(trie, "bog")
// }

// func quickSort(arr *[]int, leftInd int, rightInd int) {
// 	ptr := leftInd
// 	for i := leftInd; i < len(*arr)-1; i++ {
// 		if (*arr)[i] < (*arr)[rightInd] {
// 			(*arr)[i], (*arr)[ptr] = (*arr)[ptr], (*arr)[i]
// 			ptr += 1
// 		}
// 	}
// 	(*arr)[rightInd], (*arr)[ptr] = (*arr)[ptr], (*arr)[rightInd]
// 	if (ptr - leftInd) > 1 {
// 		quickSort(arr, leftInd, ptr-1)
// 	}
// 	if (rightInd - ptr) > 1 {
// 		quickSort(arr, ptr+1, rightInd)
// 	}
// }

// func main() {
// 	// remove any duplicates from this
// 	duplicates := []int{6, 2, 7, 9, 3, 5, 7, 8, 3, 6, 8}

// 	removed_dups := []int{}
// 	for _, num := range duplicates {
// 		if !slices.Contains(removed_dups, num) {
// 			removed_dups = append(removed_dups, num)
// 		}
// 	}

// 	fmt.Println("removed duplicates", removed_dups)

// 	quickSort(&removed_dups, 0, len(removed_dups)-1)
// 	fmt.Println("after partitioning", removed_dups)
// }

// type Inventory []Item

// func (i *Inventory) addToCart(name string, count int, cart *[]Item) bool {
// 	for index, item := range *i {
// 		if item.Name == name {
// 			if count < item.Count {
// 				(*i)[index].Count -= count
// 				*cart = append(*cart, Item{Id: item.Id, Name: item.Name, Count: count})
// 				return true
// 			} else {
// 				return false
// 			}
// 		}
// 	}
// 	return false
// }

// type Item struct {
// 	Id    int
// 	Name  string
// 	Count int
// }

// func main() {
// 	currentInventory := Inventory{
// 		{Id: 1, Name: "Apples", Count: 250},
// 		{Id: 2, Name: "Cherry", Count: 650},
// 		{Id: 3, Name: "Chickoo", Count: 50},
// 		{Id: 4, Name: "Grapes", Count: 90},
// 		{Id: 5, Name: "Mangoes", Count: 150},
// 	}

// 	myCart := []Item{}
// 	if ok := currentInventory.addToCart("Chickoo", 25, &myCart); !ok {
// 		fmt.Println("Couldn't add")
// 	}
// 	if ok := currentInventory.addToCart("Grapes", 100, &myCart); !ok {
// 		fmt.Println("Couldn't add Grapes")
// 	}
// 	fmt.Println("Inv", currentInventory)
// 	fmt.Println("Cart", myCart)
// }

// type TreeNode struct {
// 	Val   int
// 	Left  *TreeNode
// 	Right *TreeNode
// }

// func main() {
// 	slices := []int{1, 5, 2}
// 	sort.Ints(slices)
// 	fmt.Println(slices)

// 	fmt.Println(reflect.TypeOf(slices))
// 	reflect.Kind()
// }

// func createTree(allNodes []int, currIndex int) *TreeNode {
// 	if currIndex >= len(allNodes) {
// 		return nil
// 	}
// 	fmt.Println("curr", allNodes, allNodes[currIndex])
// 	if allNodes[currIndex] == -1 {
// 		return nil
// 	}
// 	return &TreeNode{
// 		Val:   allNodes[currIndex],
// 		Left:  createTree(allNodes, currIndex*2),
// 		Right: createTree(allNodes, currIndex*2+1),
// 	}
// }

// func printBST(root *TreeNode) {
// 	if root == nil {
// 		return
// 	}
// 	fmt.Println("val", root.Val)
// 	printBST(root.Left)
// 	printBST(root.Right)
// }

// func deleteVal(root *TreeNode, val int) {
// 	if root.Val ==
// }

// func main() {
// 	nodes := []int{-1, 5, 3, 6, 2, 4, -1, 7}
// 	rootNode := createTree(nodes, 1)
// 	printBST(rootNode)
// }

// func quickSort(items []int, leftBound int, rightBound int) []int {
// 	if leftBound >= rightBound {
// 		fmt.Println("here", leftBound, rightBound)
// 		return items
// 	}
// 	partition := items[rightBound]
// 	lp := leftBound - 1 // everything left of lp (inclusive of lp) is less than the partition
// 	rp := leftBound     // iterate through the whole list
// 	for rp < rightBound {
// 		if items[rp] < partition {
// 			fmt.Println(items[rp], partition, items[rp] <= partition)
// 			lp += 1
// 			items[rp], items[lp] = items[lp], items[rp]
// 		}
// 		rp += 1
// 	}
// 	items[lp+1], items[rightBound] = items[rightBound], items[lp+1]
// 	if diff := rightBound - leftBound; diff > 1 {
// 		items = quickSort(items, leftBound, lp)    // quickSort Left
// 		items = quickSort(items, lp+2, rightBound) // quickSort Right
// 	}
// 	return items
// }

// // take rightmost item
// func popStack(stack []int) (int, []int) {
// 	lastIndex := len(stack) - 1
// 	return stack[lastIndex], stack[:lastIndex]
// }

// func pushStack(stack []int, item int) []int {
// 	return append(stack, item)
// }

// type Node struct {
// 	value int
// 	left  *Node
// 	right *Node
// }

// func siftDown(index int, heapList *[]int) {
// 	tmpList := *heapList
// 	fmt.Println("starting", tmpList)
// 	for index < len(tmpList) {
// 		leftIndex := 2 * index
// 		rightIndex := 2*index + 1
// 		// var maxIndex int
// 		leftValue := -1
// 		rightValue := -1
// 		if leftIndex < len(tmpList) {
// 			leftValue = tmpList[leftIndex]
// 		}
// 		if rightIndex < len(tmpList) {
// 			rightValue = tmpList[rightIndex]
// 		}
// 		if leftValue == -1 && rightValue == -1 {
// 			break
// 		}
// 		fmt.Println(tmpList[index], leftValue, rightValue)
// 		if leftValue > rightValue && leftValue > tmpList[index] {
// 			fmt.Println("swapping", tmpList[index], index, leftValue, leftIndex)
// 			tmpList[index], tmpList[leftIndex] = tmpList[leftIndex], tmpList[index]
// 			index = leftIndex
// 		}
// 		if rightValue > leftValue && rightValue > tmpList[index] {
// 			fmt.Println("swapping", tmpList[index], index, rightValue, rightIndex)
// 			tmpList[index], tmpList[rightIndex] = tmpList[rightIndex], tmpList[index]
// 			index = rightIndex
// 		}
// 		fmt.Println(tmpList)
// 		fmt.Println()
// 	}
// 	heapList = &tmpList
// }

// func inOrderTraverse(n *Node) {
// 	if n.left != nil {
// 		inOrderTraverse(n.left)
// 	}
// 	fmt.Println("VISIT", n.value)
// 	if n.right != nil {
// 		inOrderTraverse(n.right)
// 	}
// }

// func main() {
// 	// unsorted := []int{5, 8, 2, 4, 7, 9, 1, 2, 3}
// 	// sorted := quickSort(unsorted, 0, len(unsorted)-1)
// 	// fmt.Println("sorted", sorted)

// 	// DFS

// 	// nodes := map[int][]int{
// 	// 	1: {2, 3},
// 	// 	2: {1},
// 	// 	3: {1, 4},
// 	// 	4: {3, 5},
// 	// 	5: {4},
// 	// }
// 	// visited := []int{}
// 	// stack := []int{}
// 	// for k, v := range nodes {
// 	// 	if !slices.Contains(visited, k) {
// 	// 		fmt.Println("visiting", k)
// 	// 		visited = append(visited, k)
// 	// 		neighbors := v
// 	// 		for _, n := range neighbors {
// 	// 			if !slices.Contains(visited, n) {
// 	// 				stack = pushStack(stack, n)
// 	// 			}
// 	// 		}
// 	// 	}
// 	// 	for len(stack) > 0 {
// 	// 		var curr int
// 	// 		curr, stack = popStack(stack)
// 	// 		fmt.Println("visiting", curr)
// 	// 		visited = append(visited, curr)
// 	// 		neighbors := nodes[curr]
// 	// 		for _, n := range neighbors {
// 	// 			if !slices.Contains(visited, n) {
// 	// 				stack = pushStack(stack, n)
// 	// 			}
// 	// 		}
// 	// 	}
// 	// }

// 	// first heapify
// 	// list := []int{3, 5, 6, 21, 2, 5, 12, 34}
// 	// list = append([]int{0}, list...)

// 	// for i, _ := range slices.Backward(list) {
// 	// 	// get curr and parent
// 	// 	if i == 0 {
// 	// 		break
// 	// 	}
// 	// 	siftDown(i, &list)
// 	// }

// 	// fmt.Println("END", list)

// 	// build a BST from this list

// 	list := []int{3, 5, 6, 21, 2, 1, 12, 34}
// 	bst := &Node{
// 		value: list[0],
// 		left:  nil,
// 		right: nil,
// 	}
// 	for i := 1; i < len(list); i += 1 {
// 		newNode := Node{
// 			value: list[i],
// 			left:  nil,
// 			right: nil,
// 		}
// 		curr := bst
// 		cont := true
// 		for cont {
// 			if newNode.value < curr.value {
// 				if curr.left == nil {
// 					curr.left = &newNode
// 					break
// 				} else {
// 					curr = curr.left
// 				}
// 			} else if newNode.value > curr.value {
// 				if curr.right == nil {
// 					curr.right = &newNode
// 					break
// 				} else {
// 					curr = curr.right
// 				}
// 			}
// 		}
// 	}
// 	inOrderTraverse(bst)
// }
