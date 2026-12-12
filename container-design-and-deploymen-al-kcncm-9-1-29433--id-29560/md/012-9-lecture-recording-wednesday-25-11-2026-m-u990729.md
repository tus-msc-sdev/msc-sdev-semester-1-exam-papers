# #9. Lecture Recording Wednesday 25/11/2026

| File | [![pdf] #9. Lecture Recording Wednesday 25/11/2026][p-link] | [![moodle]][m-link] [![zoom]][z-link] |
|------|-------------------------------------------------------------|---------------------------------------|
|      | [![mp4] Original][o-link]                                   |                                       |
|      |                                                             |                                       |

<!-- Reusable icon and file link references -->

[moodle]: ../../.icons/moodle-16.png
[mp4]: ../../.icons/mp4-16.png
[pdf]: ../../.icons/pdf-16.png
[zoom]: ../../.icons/zoom-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/url/view.php?id=990729>
[z-link]: <https://tus-ie.zoom.us/rec/share/UMBjCUnX42N-buWXBby-NHo5BkDDtCeLXrkGEjECrKL69NAVHYmKHWZUNV3Y0v60.CBcjqchDkB864KMn>
[o-link]: <../original/012-9-lecture-recording-wednesday-25-11-2026-m-u990729.mp4>
[p-link]: <../pdf/012-9-lecture-recording-wednesday-25-11-2026-m-u990729.pdf>

---

## Transcript

(Transcribed by TurboScribe. Go Unlimited to remove this message.)

You see the simplest way to increase capacity. So if we have initially a one replica, we can do a kubectl scale deployment, minus minus replicas is equal to three, for example. But we're not manually creating two additional pods.

What we're actually doing is changing the desired state of the deployment. So yeah, we see three pods running. So scaling is actually, it's a configuration change and that's a property that must be, yeah.

And then we can have auto-scaling, but we have auto-scaling. Manual scaling kind of will help you decide when the replica count should change, but then you can also have auto-scaling. So with auto-scaling, let's see now this slide, 511.

You have this concept of horizontal pod auto-scaler, which will let Kubernetes make that decision using observed metrics. So what are metrics? Bit like on the AWS side of things, CPU utilization, there is policies that can be there. And then the action that we'll take would be to increase and decrease.

So if product CPU utilization, for example, increases beyond target, then the auto-scaler might increase the number of pods. And again, there's always going to be a delay between the scaling, deciding to scale and the additional pods becoming ready. And this is the thing that I really like with Kubernetes is rolling updates.

So rolling updates will allow you to bring in a new application gradually rather than replacing every single instance at once. So in this case, if you imagine that a version one of product is currently serving requests and we want to update it to version two, Kubernetes will begin creating new pods while it will remove the old ones accordingly. And then in our YAML file, we can say how many we'll allow it to create, what's the maximum number.

So if we want five pods, it might go to seven pods at some stage because we might allow it to go to seven or eight because it will bring in three new ones and let the traffic go to them. And then it'll start to knock out the old ones. So that's the rolling updates.

And then the other good thing about this is that we can roll back. If the readiness fails, we can roll back to the, and recover from a bad change. So it's safe deployment will require us a way to introduce change and a way to recover from an unsuccessful change.

There's like a failure experiment that we could do. If you had a version of an image that was bad, actually, if the second version of the image didn't work, you'd have to get it to go backwards. And the last slide or two in this that I'll skip kind of over them is like cost and sustainability.

So like you always have to take into account how much is it going to cost that if you're over provisioning, if you're under provisioning, if you're trying to get it the right size, otherwise you're wasting resources. So operational cost and sustainability. And the last kind of in this here is what Kubernetes can solve and what it cannot.

Yeah. So what I can say then is, okay, you're asking about the exam paper. So one second.

And I will just stop sharing that for a second. And I'll go through a few bits here first on the structure of the paper. Okay, so you know that the paper is two hours and it's three out of four questions.

And well, the questions will be a bit mixed, I suppose. So the first question is looking at moving from a virtual environment into containerized deployment. So what you'd need to be looking at there is how containerization, it's containerization compared to VM.

So how does containerization change the deployment unit? And what's the benefits and limitations of moving to a containerized unit? So like in those kind of answers, you'd need to look at the application design and you'd need to look at the operational implications as well. And when you move into containerized environment, the container could still run on the development environment, but it could fail in another environment. So what might cause that? And how do you make that deployment more reliable? And then like, if we look at containers, how do containers drift? Let's say, so you have to look at the whole life cycle.

So we create an image. So let's say I create an image and then I log into the image and I make some changes to it. But if that container is stopped and then if I recreate another container from the same image again, then I've kind of lost my updates.

So yeah. So I'd say that the first question on the paper is about moving from, it's really on containerization. It's on moving from a virtual machine or virtual machines to deploy in as containers.

And then what are the issues with containers that they may fail in one environment, not in another environment? And then also like, how do you maintain your images so that you don't get drift, let's say, in your containers? Question two is on Dockerfiles. So there's like, I'll go through in a minute on the exam revision, there's stuff on Dockerfiles. So it's like about if you had, it's evaluating Dockerfiles basically.

So you'd be given two Dockerfiles and looking to see, is everything in the right order in them? If you have maybe issues with them. Yeah. So basically looking for issues in the Dockerfiles and suggesting improvements to the Dockerfiles and the benefits of it.

Well, that's kind of half a question in question two. And then the second half of that would be looking at security risks in containerized systems. And that's based on the paper that's on Moodle there and that we can have a look at the review of it in a minute.

The third question is on AWS. So if you have an application architecture on load balancer, product service, coupon service, the one that you did, I think it's really asking to design an investigation about how you might horizontally scale the product service. So it's really, what metrics observations would you collect and why are they useful? And how would you compare your single instance baseline with the scale deployment? Which is basically the assignment that you have done.

And that's half a question, I suppose. And the second half of question three is on deploying the product service as a Kubernetes pod. So if we deployed Kubernetes, we deployed the product service as a pod and we increase the number of replicas to four, how might that affect the behavior of the application? And what improvements, limitations or dependencies would you consider when deciding if an application is going to be more scalable or more resilient? And we have a question on Docker Compose.

So question four, half of it is on Docker Compose. So that would be like, for example, looking at Docker Compose file and identifying some design or operational issues with it. And then four B is on health checks, and health management in Kubernetes.

So we had the, talked about the probes there a few minutes ago, that would be the idea there. Okay, so I'm just gonna go back to Moodle because there are actually revision topics on Moodle that narrows in and focuses on these topics. So I'll just share my screen back there again.

And Mary, will there be any question on Helm? Held? Helm, Helm, H-E-L-M, Helm. No, no. Okay, thanks.

No. No, I haven't covered it and I left it out this year. So, yeah, because yeah, I left it out.

So no, there's no question on Helm, no. So you can go through this kind of revision guide, which is certain things to know on each topic, but then you should also go through, I did this Maven tutorial here and I did the container design. So the container design is typical example of how you might be asked to look at Docker files and review them or critique them or whatever.

And this one here then is the security or the, well, it says Kubernetes security, but it's security in containers. This one is about the AWS and horizontal, the AWS and the horizontal scaling. And this one is about the health checks in Kubernetes.

And this one is looking at Docker compose files. So I would focus on these ones if I were you and also on these ones here. So that's the structure and the layout of the paper.

So I might just do the, yeah, for example. Yeah, so read that paper on the health checks because it's actually quite interesting, but I've summarized it then in the exam revision slides there, this one here. So I won't get all of these done now tonight, but you can read through them because it's just focusing really on what's in the other slides.

But this one is, and they're not long slide sets, there's not that many slides in them. Okay, so this one is a paper of the summary. So it's looking at exposure or what gives exposure in containerized system.

So it's like misconfigured containers. So in the paper, like the researchers, they did an internet scale measurement and it was a real study and they identified whatever's the number there over a million exposed misconfigured container management components. So that included Kubernetes components like the API server, the Kubelet, ECTD, the Docker daemons, the registry API.

So all of these systems, which is actually much more serious because you're getting in at a higher level. So that was a big concern that some of these systems were still using default configurations or outdated software versions. And they did show like information leakage and remote code execution in the real environments.

And they also find that old software versions created opportunities for attacks that exploited vulnerabilities that were already publicly known. So why does that actually matter? Well, like some of these are management interfaces, not ordinary application endpoints. So they have authority over the workload so they can do serious damage if a hacker got in at this level into your system.

So the second slide here is identifying the main container management components that have been examined in the paper. So as I said, they're not ordinary application endpoints. You have the API server, like the central Kubernetes API, which is going to expose the cluster states and the management functions.

And that's like the central Kubernetes API. So if it's exposed or weakly protected, like a hacker is going to get access to valuable information about the cluster or potentially interact with the cluster resources and so on. And so like, I mean, even the last one there, the Docker registry API will store and serve the container image.

So if it's misconfigured, it could expose private images or it could allow manipulation of image repositories. So again, if you got at that and put in a kind of a rogue image in there, you could be in serious bother as well. And the more authority like that the component has over the platform, the bigger the potential impact you're going to have if that component is compromised.

So exposure alone is not the whole story. So the first step is that like a management component is publicly reachable. So that will give you an attack surface, but that doesn't alone mean that the system is going to be compromised.

The risk is a lot greater if that's combined with a weak or a default configuration. Like for example, given excessive permissions or insecure network settings. So I suppose if a component is also running a known kind of vulnerable version of software or allow some unauthenticated access, then the hacker will be able to gain a nice feature for themselves.

They're like viewing the cluster information or accessing sensitive configuration or even executing commands. So that point, the problem can move sort of beyond the exposed component itself to actually. So the important message there is not to expose.

It's not simply to do not expose Kubernetes components. If you expose them and you have weak internal configuration or if you have excessive privilege or vulnerable software, then you have a very credible attack path there. So these are going through the risks that have been identified in that paper.

And the first one is information leakage. So an attacker doesn't need remote code execution to cause harm. They can simply be able to query an endpoint to give information that should remain internal.

So we all see like examples of that all the time with like data breaches, for example, systems being hacked. So the paper, I think, showed that exposed components, yeah, so could disclose details as like container, the container and image name, software versions, environment variables, running applications, cluster information, secret values, authentication information. And that's immediate impact is data breach, lack of confidentiality.

But it can also help the hackers to understand the internal structure of the system. So if you've known vulnerabilities, for example. And then we move on to remote code execution.

So that's kind of a serious risk. It's one of the more serious ones that's been discussed in the paper. So, yeah, if a hacker can read files or credentials or application data, they could have a much kind of broader access than they would normally have in a restricted environment.

So the key points from this one here, I think is that the remote code execution then will turn a exposed management component into kind of a path that can be compromised. And if you've got any kind of privileged execution, well, that will even make it even worse. The third one is with the image or resource manipulation.

So container images are supposed to be the trusted deployment artifacts. So I think in the paper, they found that there was misconfigured Docker registry APIs could allow a hacker to interact with image repositories. So an attacker there could potentially, they could delete an image and they could maybe replace it with a malicious image using the same name.

So again, a lot of damage if you can do that. So the danger there would be the malicious image might be pulled later on and deployed as though it were a trusted image. So again, the software being deployed could be altered there or replaced without any authorization.

And this part, what they found was that, default or outdated configurations will increase. It's not a matter of just getting access to it, but if you can get access and if you've got default or outdated configurations, that makes the problem a lot worse. So they become especially dangerous when components are internet facing then.

So the default configurations will make it a lot easier to discover and access. And I think the paper found that there was widespread use of default ports and anonymous access being allowed. And if anonymous users are being given excessive permissions, then attackers will be able to get a cluster resources such as pods and nodes without even authenticating.

So I think the key point here is that, default doesn't necessarily mean secure for a particular deployment. The admin still need to decide deliberately who should be able to reach and use the interfaces. And on the other side, then you've got the risk of outdated software.

So because the vulnerability in software is like publicly known, so attackers will know which versions are affected. And that's why you have people rushing to patch their systems. Those vulnerabilities can be exploited as well.

So as one day attacks, they're described as attacks against vulnerabilities that are already known and documented. So it's more the dangerous combination that you have. When you have the internet exposure and the known vulnerability.

And this slide is kind of like looking at the simple attack sequence that they have identified in the paper. So you begin with discovery, then you have, if you have weak authentication, then the attacker can get at the images and containers and looks at what's running, what images are present. And from there, they might be able to execute command inside the container, in which case then they might be able to read data or modify files or workloads or disrupt services.

So that's kind of the work path chain. This is looking at the security, just makes the consequence more explicit or at the different, so for example, remote code execution might allow an attacker to read secrets, that would be confidentiality, modify workloads, stop services that affects the availability. So it's the confidentiality, the integrity and the availability, how does it affect those three things? But one weakness can affect more than one.

And then you've got the mitigation. So again, in the paper, they went through the mitigation, reduce network exposure, enforce authentication and lease privilege, patch supported versions, not to have outdated software. And yeah, finally, it's just the revision points there and the reference to the paper.

Okay, so I'm going to have to hop off there and I'm going to stop there. So that's the one that will give you the information you need and it's a summary of the paper, but then you also need to look at the other slides that are there on, say on the Moogle page, on the horizontal scaling, the health checks and the Docker compose. And they're quite short.

There's nine or 10 and have a look at the revision guide there. And I've already walked through the structure of the paper earlier on as well. But if you've got it, I can't take any questions now, but if you do have any questions later on, you can send me an email.

I know a couple of people are asking questions there. If they're in the chat, I might try and answer them later, not now, because I do need to jump off and you've got another class as well, so. Thanks, Mary.

Yeah. Okay, but good luck with the exam and if you have questions, just drop me an email. If there's something I haven't answered, drop me an email and I'll try and answer it.

(Transcribed by TurboScribe. Go Unlimited to remove this message.)
