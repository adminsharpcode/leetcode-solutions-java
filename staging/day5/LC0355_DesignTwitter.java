import java.util.*;

/**
 * Problem: 355. Design Twitter
 * Difficulty: Medium
 * Category: Hash Table, Linked List, Design, Heap
 *
 * Algorithm:
 * Store per-user tweet linked nodes stamped with global time counter.
 * K-way merge top 10 tweets from self + followees using a max-heap.
 *
 * Time Complexity: O(K log F)
 * Space Complexity: O(U + T)
 */
public class LC0355_DesignTwitter {

    private int timestamp = 0;
    private Map<Integer, Tweet> tweets = new HashMap<>();
    private Map<Integer, Set<Integer>> following = new HashMap<>();

    private static class Tweet {
        int id, time;
        Tweet next;
        Tweet(int id, int time, Tweet next) {
            this.id = id;
            this.time = time;
            this.next = next;
        }
    }

    public void postTweet(int userId, int tweetId) {
        tweets.put(userId, new Tweet(tweetId, ++timestamp, tweets.get(userId)));
    }

    public List<Integer> getNewsFeed(int userId) {
        PriorityQueue<Tweet> pq = new PriorityQueue<>((a, b) -> b.time - a.time);
        Set<Integer> users = new HashSet<>(following.getOrDefault(userId, Collections.emptySet()));
        users.add(userId);
        for (int uid : users) {
            if (tweets.get(uid) != null) pq.offer(tweets.get(uid));
        }
        List<Integer> feed = new ArrayList<>();
        while (!pq.isEmpty() && feed.size() < 10) {
            Tweet top = pq.poll();
            feed.add(top.id);
            if (top.next != null) pq.offer(top.next);
        }
        return feed;
    }

    public void follow(int followerId, int followeeId) {
        following.computeIfAbsent(followerId, k -> new HashSet<>()).add(followeeId);
    }

    public void unfollow(int followerId, int followeeId) {
        Set<Integer> set = following.get(followerId);
        if (set != null) set.remove(followeeId);
    }

    public static void main(String[] args) {
        LC0355_DesignTwitter twitter = new LC0355_DesignTwitter();
        twitter.postTweet(1, 5);
        System.out.println(twitter.getNewsFeed(1)); // [5]
        twitter.follow(1, 2);
        twitter.postTweet(2, 6);
        System.out.println(twitter.getNewsFeed(1)); // [6, 5]
    }
}
