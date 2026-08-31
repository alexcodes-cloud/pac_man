#include <unistd.h>
#include <stdio.h>

void rle(char *s)
{
	int i = 0;
	int count = 0;
	char c = s[0];
	
	while (s[i])
	{
		if (s[i] == c)
			count++;
		
		if (s[i] != c || !s[i + 1])
		{
			if (count > 1)
			{
				char n = 48 + count;
				write(1, &n, 1);
			}
			write(1, &c, 1);
			c = s[i];
			count = 1;
		}
		i++;
	}
	if (count == 1)
		write(1, &c, 1);
}


int main(int ac, char **av)
{
	if (ac > 1)
		rle(av[1]);
	write(1, "\n", 1);
}
