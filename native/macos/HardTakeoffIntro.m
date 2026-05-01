#import <AVFoundation/AVFoundation.h>
#import <CoreGraphics/CoreGraphics.h>
#import <Foundation/Foundation.h>

static AVAsset *asset = nil;
static AVAssetImageGenerator *imageGenerator = nil;
static AVPlayerItem *playerItem = nil;
static AVPlayerItemVideoOutput *videoOutput = nil;
static AVPlayer *player = nil;
static int videoWidth = 0;
static int videoHeight = 0;
static double videoDuration = 0.0;

static void cleanup(void)
{
	if (player != nil)
	{
		[player pause];
		player = nil;
	}

	imageGenerator = nil;
	videoOutput = nil;
	playerItem = nil;
	asset = nil;
	videoWidth = 0;
	videoHeight = 0;
	videoDuration = 0.0;
}

int ht_intro_open(const char *path, int *width, int *height, double *duration)
{
	@autoreleasepool
	{
		cleanup();

		if (path == NULL)
			return -1;

		NSString *pathString = [NSString stringWithUTF8String:path];
		if (pathString == nil)
			return -2;

		NSURL *url = [NSURL fileURLWithPath:pathString];
		asset = [AVAsset assetWithURL:url];
		if (asset == nil)
			return -3;

		NSArray<AVAssetTrack *> *tracks = [asset tracksWithMediaType:AVMediaTypeVideo];
		if ([tracks count] == 0)
			return -4;

		AVAssetTrack *track = [tracks objectAtIndex:0];
		CGSize naturalSize = [track naturalSize];
		CGAffineTransform transform = [track preferredTransform];
		CGSize transformed = CGSizeApplyAffineTransform(naturalSize, transform);
		videoWidth = (int)llround(fabs(transformed.width));
		videoHeight = (int)llround(fabs(transformed.height));
		if (videoWidth <= 0 || videoHeight <= 0)
		{
			videoWidth = (int)llround(naturalSize.width);
			videoHeight = (int)llround(naturalSize.height);
		}

		videoDuration = CMTimeGetSeconds([asset duration]);
		if (!isfinite(videoDuration) || videoDuration <= 0.0)
			return -5;

		imageGenerator = [[AVAssetImageGenerator alloc] initWithAsset:asset];
		imageGenerator.appliesPreferredTrackTransform = YES;

		NSDictionary *pixelBufferAttributes = @{
			(id)kCVPixelBufferPixelFormatTypeKey: @(kCVPixelFormatType_32BGRA),
		};
		videoOutput = [[AVPlayerItemVideoOutput alloc] initWithPixelBufferAttributes:pixelBufferAttributes];
		playerItem = [AVPlayerItem playerItemWithAsset:asset];
		[playerItem addOutput:videoOutput];
		player = [AVPlayer playerWithPlayerItem:playerItem];

		if (width != NULL)
			*width = videoWidth;
		if (height != NULL)
			*height = videoHeight;
		if (duration != NULL)
			*duration = videoDuration;

		return 0;
	}
}

int ht_intro_start_audio(void)
{
	@autoreleasepool
	{
		if (player == nil)
			return -1;

		[player seekToTime:kCMTimeZero];
		[player play];
		return 0;
	}
}

int ht_intro_copy_frame(double seconds, unsigned char *buffer, int bufferSize)
{
	@autoreleasepool
	{
		if (imageGenerator == nil || buffer == NULL)
			return -1;

		const int expectedSize = videoWidth * videoHeight * 4;
		if (videoWidth <= 0 || videoHeight <= 0 || bufferSize < expectedSize)
			return -2;

		if (videoOutput != nil && player != nil)
		{
			CMTime itemTime = [player currentTime];
			CVPixelBufferRef pixelBuffer = [videoOutput copyPixelBufferForItemTime:itemTime itemTimeForDisplay:NULL];
			if (pixelBuffer != NULL)
			{
				CVPixelBufferLockBaseAddress(pixelBuffer, kCVPixelBufferLock_ReadOnly);
				void *baseAddress = CVPixelBufferGetBaseAddress(pixelBuffer);
				size_t sourceWidth = CVPixelBufferGetWidth(pixelBuffer);
				size_t sourceHeight = CVPixelBufferGetHeight(pixelBuffer);
				size_t sourceStride = CVPixelBufferGetBytesPerRow(pixelBuffer);

				int rows = (int)MIN((size_t)videoHeight, sourceHeight);
				int rowBytes = (int)MIN((size_t)(videoWidth * 4), sourceWidth * 4);
				for (int y = 0; y < rows; y++)
					memcpy(buffer + y * videoWidth * 4, ((unsigned char *)baseAddress) + y * sourceStride, rowBytes);

				CVPixelBufferUnlockBaseAddress(pixelBuffer, kCVPixelBufferLock_ReadOnly);
				CVPixelBufferRelease(pixelBuffer);
				return 0;
			}
		}

		// No new frame is available yet. Keep displaying the previous frame.
		return 1;

	}
}

void ht_intro_stop(void)
{
	@autoreleasepool
	{
		cleanup();
	}
}
