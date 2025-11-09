package ds

type Queue struct {
	Items []int
}

func (q *Queue) Push(new int) {
	q.Items = append(q.Items, new)
}

func (q *Queue) Pop() int {
	tmp := q.Items[0]
	q.Items = q.Items[1:]
	return tmp
}
