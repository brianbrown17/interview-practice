package ds

import (
	"testing"

	"github.com/onsi/gomega"
)

func TestPush(t *testing.T) {
	g := gomega.NewWithT(t)
	startQ := Queue{
		Items: []int{1, 2},
	}
	expectedItems := []int{1, 2, 3}
	startQ.Push(3)
	g.Expect(startQ.Items).To(gomega.Equal(expectedItems))
}

func TestPop(t *testing.T) {
	g := gomega.NewWithT(t)
	startQ := Queue{
		Items: []int{1, 2},
	}
	expectedItems := []int{2}
	popReturn := startQ.Pop()
	g.Expect(popReturn).To(gomega.Equal(1))
	g.Expect(startQ.Items).To(gomega.Equal(expectedItems))
}
